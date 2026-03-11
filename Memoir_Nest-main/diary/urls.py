from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('entry/new/', views.create_entry, name='create_entry'),
    path('entry/<int:pk>/', views.view_entry, name='view_entry'),
    path('entry/<int:pk>/edit/', views.edit_entry, name='edit_entry'),
    path('entry/<int:pk>/delete/', views.delete_entry, name='delete_entry'),
    path('entry/<int:pk>/share/', views.share_entry, name='share_entry'),
    path('entry/<int:pk>/request-access/', views.request_access, name='request_access'),
    path('entry/<int:pk>/export-pdf/', views.export_pdf, name='export_pdf'),
    path('requests/', views.manage_requests, name='manage_requests'),
    path('requests/<int:pk>/<str:action>/', views.process_request, name='process_request'),
    path('search/', views.search_entries, name='search_entries'),
    path('upgrade-to-premium/', views.upgrade_to_premium, name='upgrade_to_premium'),
    path('payment-callback/', views.payment_callback, name='payment_callback'),
    
    # Admin Dashboard URLs - Changed prefix from 'admin/' to 'dashboard/'
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/users/', views.admin_users, name='admin_users'),
    path('dashboard/entries/', views.admin_entries, name='admin_entries'),
    path('dashboard/access-requests/', views.admin_access_requests, name='admin_access_requests'),
    path('dashboard/stats/', views.admin_stats, name='admin_stats'),
    path('dashboard/settings/', views.admin_settings, name='admin_settings'),
    path('dashboard/export/', views.admin_export, name='admin_export'),
    path('dashboard/toggle-premium/<int:user_id>/', views.admin_toggle_premium, name='admin_toggle_premium'),
    path('dashboard/deactivate-user/<int:user_id>/', views.admin_deactivate_user, name='admin_deactivate_user'),
    path('dashboard/delete-entry/<int:entry_id>/', views.admin_delete_entry, name='admin_delete_entry'),
    path('dashboard/process-request/<int:request_id>/<str:action>/', views.admin_process_request, name='admin_process_request'),
    
    # New admin detail pages - Changed prefix from 'admin/' to 'dashboard/'
    path('dashboard/users-details/', views.admin_users_details, name='admin_users_details'),
    path('dashboard/entries-details/', views.admin_entries_details, name='admin_entries_details'),
    path('dashboard/templates-details/', views.admin_templates_details, name='admin_templates_details'),
    path('dashboard/fonts-details/', views.admin_fonts_details, name='admin_fonts_details'),
    path('dashboard/premium-users-details/', views.admin_premium_users_details, name='admin_premium_users_details'),
    path('dashboard/active-shares/', views.admin_active_shares, name='admin_active_shares'),
    path('dashboard/edit-user/<int:user_id>/', views.admin_edit_user, name='admin_edit_user'),
    
    # Authentication URLs
    path('accounts/login/', views.CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),
] 