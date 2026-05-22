from django.shortcuts import render, get_object_or_404, redirect
from .models import Pet, Owner, MedicalCard, Appointment
from collections import Counter

def index(request):
    query = request.GET.get('q', '')
    tab = request.GET.get('tab', 'pets')
    
    pets = Pet.objects.all()
    if query:
        pets = pets.filter(nickname__icontains=query)
    
    owners = Owner.objects.all()
    if query:
        owners = owners.filter(name__icontains=query)
    
    cards = MedicalCard.objects.all()
    if query:
        cards = cards.filter(number__icontains=query)
    
    appointments = Appointment.objects.all().order_by('-date')
    
    total_pets = Pet.objects.count()
    total_owners = Owner.objects.count()
    total_appointments = Appointment.objects.count()
    active_pets = Pet.objects.all().order_by('-id')[:5]
    
    breed_list = [pet.breed for pet in Pet.objects.all() if pet.breed]
    breed_stats = Counter(breed_list)
    
    context = {
        'tab': tab,
        'query': query,
        'pets': pets,
        'owners': owners,
        'cards': cards,
        'appointments': appointments,
        'total_pets': total_pets,
        'total_owners': total_owners,
        'total_appointments': total_appointments,
        'active_pets': active_pets,
        'breed_stats': dict(breed_stats.most_common(5)),
    }
    return render(request, 'core/index.html', context)

def pet_detail(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    appointments = pet.appointments.all().order_by('-date')
    
    diagnoses = []
    treatments = []
    vaccinations = []
    for app in appointments:
        diagnoses.extend(app.diagnoses.all())
        treatments.extend(app.treatments.all())
        vaccinations.extend(app.vaccinations.all())
    
    context = {
        'pet': pet,
        'appointments': appointments,
        'diagnoses': diagnoses,
        'treatments': treatments,
        'vaccinations': vaccinations,
    }
    return render(request, 'core/pet_detail.html', context)


def pet_delete(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    if request.method == 'POST':
        pet.delete()
        return redirect('index')
    else:
        return render(request,'core/pet_confirm_delete.html', {'pet': pet})
    
    

def pet_edit(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)  
    if request.method == 'POST':
        pet.nickname = request.POST.get('nickname')  
        pet.breed = request.POST.get('breed')
        pet.color = request.POST.get('color')
        pet.save()
        return redirect('pet_detail', pet_id=pet.id)  
    
    else:
        return render(request, 'core/pet_edit.html', {'pet': pet})  
        