from django.contrib import admin
from django.db.models import Count
from keras.src.saving.saving_api import save_model

from .models import Cake, Baker

# Register your models here.
class CakeAdmin(admin.ModelAdmin):
    def has_change_permission(self, request, obj=None):
        return obj and obj.baker.user == request.user


    def save_model(self, request, obj, form, change):
        baker = Baker.objects.filter(user=request.user).first()
        baker_cakes = Cake.objects.filter(baker=baker).all()

        if not baker_cakes.count() >= 10:
            return

        total_sum = 0
        for cake in baker_cakes:
            total_sum += cake.price

        if not total_sum + obj.price >= 10000:
            return

        old_cake = Cake.objects.filter(baker=baker).first()

        if change and total_sum+obj.price-old_cake.price >= 10000:
            return

        if Cake.objects.filer(baker=baker).exists():
            return

        super(CakeAdmin,self),save_model(request,obj,form,change)



class BakerAdmin(admin.ModelAdmin):
    def has_add_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return False

    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return False

    def has_view_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return False

    def get_queryset(self, request):
        qs = super(BakerAdmin,self).get_queryset(request)
        if request.user.is_superuser:
            return qs.annotate(cake_count=Count('cake')).filter(cake_count__lt=5)
        return qs

admin.site.register(Cake, CakeAdmin)
admin.site.register(Baker, BakerAdmin)