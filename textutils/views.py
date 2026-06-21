from django.http import HttpResponse
from django.shortcuts import render

def index(request):

    return render(request,'index.html')

def analyze(request):
    #Get the text
    djtext=request.POST.get('text','default')
    removepunc=request.POST.get('removepunc', 'off')
    fullcapitalize=request.POST.get('fullcapitalize','off')
    newlineremover = request.POST.get('newlineremover', 'off')
    extraspaceremover=request.POST.get('extraspaceremover','off')
    charactercounter = request.POST.get('charactercounter', 'off')
    print(djtext)
    print(removepunc)
    print(fullcapitalize)
    print(newlineremover)
    print(extraspaceremover)
    print(charactercounter)
    if removepunc=="on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed=""
        for char in djtext:
            if char not in punctuations:
               analyzed=analyzed+char
        params={'purpose':'Remove Punctuation','analyzed_text':analyzed}

        djtext=analyzed

    if (fullcapitalize == "on"):
        analyzed = ""

        for char in djtext:
           analyzed = analyzed + char.upper()

        params = {
        'purpose': 'Changed to Uppercase',
        'analyzed_text': analyzed
         }
        djtext=analyzed


    if (newlineremover=="on"):
        analyzed = ""

        for char in djtext:
            if char !="\n" and char!="\r":

                analyzed = analyzed + char.upper()

        params = {
            'purpose': 'Remove newline',
            'analyzed_text': analyzed
        }
        djtext=analyzed


    if (extraspaceremover=="on"):
        analyzed = ""

        for index,char in enumerate(djtext):
            if djtext[index]==" " and djtext[index+1]==" ":
                pass
            else:

                analyzed = analyzed + char.upper()

        params = {
            'purpose': 'Extra Space remover',
            'analyzed_text': analyzed
        }
        djtext=analyzed


    if (charactercounter=="on"):
        count=0

        for char in djtext:

            if(char==" " or char=="\n"):
                pass
            else:
                count=count+1

        print(count)

        params={
            'purpose' : 'CharacterCounter',
            'analyzed_text':count,

        }




    if(removepunc != "on" and newlineremover!="on" and fullcapitalize != "on" and extraspaceremover!="on"):
        return HttpResponse("Please select any option and try again")


    return render(request, 'analyze.html', params)




