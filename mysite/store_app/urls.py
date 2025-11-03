from .views import (UserProfileViewSet, CategoryListView, CategoryDetailView, SubCategoryListView,
                    SubCategoryDetailView,
                    ProductListView, ProductDetailView, ProductImageViewSet, ReviewViewSet, RegisterView,
                    CustomLoginView, LogoutView, CartViewSet,CartItemViewSet)

from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register('user', UserProfileViewSet)
router.register('product_image', ProductImageViewSet)
router.register('review', ReviewViewSet)

urlpatterns =[
    path('register/', RegisterView.as_view(), name='register_list'),
    path('login/', CustomLoginView.as_view(), name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),
    path('', include(router.urls)),
    path('category/', CategoryListView.as_view(), name = 'category_list'),
    path('category/<int:pk>/', CategoryDetailView.as_view(), name = 'category_detail'),
    path('subcategory/', SubCategoryListView.as_view(), name = 'subcategory_list'),
    path('subcategory/<int:pk>/', SubCategoryDetailView.as_view(), name = 'subcategory_detail'),
    path('product/', ProductListView.as_view(), name = 'product_list'),
    path('product/<int:pk>/', ProductDetailView.as_view(), name = 'product_detail'),
    path('cart/',CartViewSet.as_view(), name = 'cart_detail'),
    path('cart_items/', CartItemViewSet.as_view({'get': 'list','post' :'create'}), name = 'cart_item_detail'),
    path('cart_items/<int:pk>/', CartItemViewSet.as_view({'put': 'update','delete': 'destroy'}), name='cart_item_detail'),
]