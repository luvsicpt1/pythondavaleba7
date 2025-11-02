from django.shortcuts import render

def info_view(request):
    context = {
        'first_name': 'ლევან',
        'last_name': 'ტყაბლაძე',
        'age': 16,
        'height': '180სმ',
        'city': 'თბილისი',
    }
    return render(request, 'information_app/info.html', context)


def hobbies_view(request):
    context = {
        'hobbies': ['ფეხბურთი', 'ვიდეო თამაშები', 'პროგრამირება', 'მუსიკ'],
        'grade': 11,
    }
    return render(request, 'information_app/hobbies.html', context)
