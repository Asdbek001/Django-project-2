from django.shortcuts import render, get_object_or_404, redirect
from .models import Project

# 1. Barcha loyihalarni ko'rsatish (Sizning kodingizga moslandi)
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'myapp/index.html', {'projects': projects})

# 2. Loyiha haqida batafsil ma'lumot (Detail)
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    return render(request, 'myapp/detail.html', {'project': project})

# 3. Loyihani tahrirlash (Update)
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    
    if request.method == "POST":
        project.title = request.POST.get('title')
        project.owner_name = request.POST.get('owner_name')
        project.short_info = request.POST.get('short_info')
        
        # Rasm yuklangan bo'lsa, uni ham yangilaymiz
        if request.FILES.get('image'):
            project.image = request.FILES.get('image')
            
        project.save()
        return redirect('project_list') # Saqlab bo'lgach, orqaga qaytadi
        
    return render(request, 'myapp/project_form.html', {'project': project})

# 4. Loyihani o'chirish (Delete)
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)
    
    # Faqat POST so'rovi kelgandagina o'chiramiz (xavfsizlik uchun)
    if request.method == "POST":
        project.delete()
        return redirect('project_list')
    
    return redirect('project_list')