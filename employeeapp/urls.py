
from django.urls import path
from .import views

urlpatterns = [
 path("",views.employee),

path('detailsview/<int:emp_id>/',views.details_view,name='details'),

path('deleteemp/<int:emp_id>/',views.delete_emp,name='delete'),

path('updateemp/<int:emp_id>/',views.update_emp,name='update'),

]
