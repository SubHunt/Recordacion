from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import RecordEntry, RecordImage
from .forms import RecordEntryForm


def home(request):
    """Home page view displaying approved records with filtering and pagination"""

    # Get filter parameters
    title_filter = request.GET.get('title', '')
    sort_by = request.GET.get('sort', '-created_at')  # Default: newest first

    # Start with approved records only
    records = RecordEntry.objects.filter(is_approved=True)

    # Apply title filter if provided
    if title_filter:
        records = records.filter(title__icontains=title_filter)

    # Apply sorting
    if sort_by == 'created_at':  # Oldest first
        records = records.order_by('created_at')
    else:  # Default: newest first
        records = records.order_by('-created_at')

    # Pagination: 10 records per page
    paginator = Paginator(records, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'title_filter': title_filter,
        'sort_by': sort_by,
    }

    return render(request, 'records/home.html', context)


def create_record(request):
    """View for creating a new record entry"""

    if request.method == 'POST':
        form = RecordEntryForm(request.POST, request.FILES)

        if form.is_valid():
            # Save the record entry but don't approve it yet
            record = form.save(commit=False)
            record.is_approved = False
            record.save()

            # Handle additional images if any
            images = request.FILES.getlist('images')
            for image in images:
                RecordImage.objects.create(image=image)
                record.images.add(RecordImage.objects.latest('id'))

            messages.success(
                request,
                'Ваш рекорд успешно добавлен и будет рассмотрен администратором в ближайшее время.'
            )

            # Redirect to the same page to show the success message
            return redirect('records:create_record')
    else:
        form = RecordEntryForm()

    return render(request, 'records/create_record.html', {'form': form})


def record_detail(request, record_id):
    """View for displaying a specific record"""

    record = get_object_or_404(RecordEntry, id=record_id)

    # Get all images except the preview image
    images = record.images.all()

    context = {
        'record': record,
        'images': images,
    }

    return render(request, 'records/record_detail.html', context)
