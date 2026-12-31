import html
from django.shortcuts import render
from core.forms import login
from django.http import HttpResponseRedirect

# Create your views here.
def home(request):
        dataset={'vid1':{'vidlgk':'https://www.youtube.com/watch?v=n2RNcPRtAiY',
          'time': '14:20',
          'mainimg':'thumbnail-1.jpg.webp',
          'smallimg':'channel-1.jpg',
          'vidname':'Talking Tech and AI with Google CEO Sundar Pichai!',
          'ownname':'Marques Brownlee',
          'disc':'3.4M views · 6 months ago'},
          
          'vid2':{'vidlgk':'https://www.youtube.com/watch?v=mP0RAo9SKZk',
          'time': '8:22',
          'mainimg':'thumbnail-2.webp',
          'smallimg':'channel-2.jpeg',
          'vidname':'Try Not TO Laugh Challenge #9',
          'ownname':' Markiplier',
          'disc':'19M views · 4 years ago'},
          
          'vid3':{'vidlgk':'https://www.youtube.com/watch?v=FgjPQQeTh1w" class="video-lgk',
          'time': '9:13',
          'mainimg':'thumbnail-3.webp',
          'smallimg':'channel-1.jpg',
          'vidname':'Crazy Tik Toks Taken Moments Before DISASTER',
          'ownname':'SSSniperWolf',
          'disc':'12M views · 1 year ago'},
          
          'vid4':{'vidlgk':'https://www.youtube.com/watch?v=094y1Z2wpJg',
          'time': '22:09',
          'mainimg':'thumbnail-4.webp',
          'smallimg':'channel-4.jpeg',
          'vidname':'The Simplest Math Problem No One Can Solve - collatz conjecture',
          'ownname':'Veritasium',
          'disc':'20M views · 4 months ago'},
          
          'vid5':{'vidlgk':'https://www.youtube.com/watch?v=86CQq3pKSUw',
            'time': '11:17',
            'mainimg':'thumbnail-5.webp',
            'smallimg':'channel-5.jpeg',
            'vidname':"Kadane's Algorithm to Maximum Sum Subarray Problem",
            'ownname':'CS Dojo',
            'disc':'519K views · 5 years ago'},

            'vid6':{'vidlgk':'https://www.youtube.com/watch?v=yXWw0_UfSFg',
            'time': '19:59',
            'mainimg':'thumbnail-6.webp',
            'smallimg':'channel-6.jpeg',
            'vidname':"Anything You Can Fit In The Circle I'll Pay For ",
            'ownname':'MrBeast',
            'disc':'141M views · 1 year ago'},

            'vid7':{'vidlgk':'https://www.youtube.com/watch?v=lFm4EM1juls',
            'time': '7:12',
            'mainimg':'thumbnail-8.webp',
            'smallimg':'channel-8.jpeg',
            'vidname':"Inside The Worlds's Biggest Passenger Plane",
            'ownname':'Tech Vision',
            'disc':'3.7M views · 10 months ago'},

            'vid8':{'vidlgk':'https://www.youtube.com/watch?v=ixmxOlcrlUc',
            'time': '13:17',
            'mainimg':'thumbnail-9.webp',
            'smallimg':'channel-9.jpeg',
            'vidname':'The SECRET to Super Human STRENGTH',
            'ownname':'ThenX',
            'disc':'20M views · 3 year ago'},

            'vid9':{'vidlgk':'https://www.youtube.com/watch?v=0nZuYyXET3s',
            'time': '4:10',
            'mainimg':'thumbnail-11.webp',
            'smallimg':'channel-11.jpeg',
            'vidname':"Dubai's Crazy Underwater Train and Other Things #only in Dubai",
            'ownname':'Destination Tips',
            'disc':'3M views · 1 year ago'},

            'vid10':{'vidlgk':'https://www.youtube.com/watch?v=GJCHksPBUjE&list',
            'time': '3:41',
            'mainimg':'thumbnail.12.avif',
            'smallimg':'channels_profile.jpg',
            'vidname':'The Stranglers - Golden Brown !!!Rare!!!',
            'ownname':'colonna427',
            'disc':'632k views · 18 years ago'},

            'vid11':{'vidlgk':'https://www.youtube.com/watch?v=VFxdSPyet3k&t=2s',
            'time': '20:15',
            'mainimg':'thumbnail-14.jfif',
            'smallimg':'channels4_profile.jpg',
            'vidname':'"I\'ve Got The Power!" The Best of Bruce\'s Powers',
            'ownname':'Big Screen Laughs &#10003;',
            'disc':'2M views · 2 weeks ago'},
            
            'vid12':{'vidlgk':'https://www.youtube.com/watch?v=IFhKB5zHWFg',
            'time': '3:00',
            'mainimg':'thumbnail-15.jfif',
            'smallimg':'chanel-pic.jpg',
            'vidname':'Paris - 3D TIMELAPSE - 300 BCE to 2025',
            'ownname':'CITY 3D TIMELAPSE',
            'disc':'2.7M views · 4 months ago'},
        
          }
        
        text = html.unescape(dataset)
        
                
        
        return render(request,'core/main.html',{'dataset':text})
                                                        

def lgin(request):
        if request.method == 'POST':
                lg=login(request.POST)
                
                if lg.is_valid():
                        print(lg.cleaned_data['user_name'])
                        print(lg.cleaned_data['password'])
                        
                        lg=login()
                        # return HttpResponseRedirect("/lg/")
                        
                        # return home(request,lg.cleaned_data)
        else:
               lg=login() 
        
        return render(request,'core/login.html',{'login':lg})
        
        


        
