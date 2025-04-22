from django.shortcuts import redirect
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Voucher 
from .forms import VoucherApplyForm
from order.models import Order

def voucher_apply(request):
    now = timezone.now()
    form = VoucherApplyForm(request.POST)
    emails = []
    user = request.user

    for i in Order.objects.all():
        emails.append(i.emailAddress)

    if form.is_valid():
        code = form.cleaned_data['code']
        try:
            voucher = Voucher.objects.get(code__iexact=code, valid_from__lte=now, valid_to__gte=now, active=True)

            if voucher.code == 'SAVE10':
                if user.email in emails:
                    request.session['voucher_id'] = None

                else:
                    request.session['voucher_id'] = voucher.id

            else:
                request.session['voucher_id'] = voucher.id
                
        except Voucher.DoesNotExist:
            request.session['voucher_id'] = None
    return redirect('cart:cart_detail')

def voucher_remove(request):
    request.session['voucher_id'] = None
    return redirect('cart:cart_detail')
