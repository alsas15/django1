from django.urls import path
from .views.auth import SignInView, SignUpView, SignOutView
from .views.catalog import (
    CategoriesView, CatalogView, PopularProductsView,
    LimitedProductsView, SalesView, BannersView,
    ProductDetailView, ProductReviewView
)
from .views.basket import BasketView
from .views.orders import OrdersView, OrderDetailView, OrderConfirmView
from .views.payment import PaymentView
from .views.profile import (
    UserProfileView, ChangePasswordView, UploadAvatarView, UpdateProfileView
)
from .views.tags import TagsListView

urlpatterns = [
    path("sign-in/", SignInView.as_view(), name="sign-in"),
    path("sign-up/", SignUpView.as_view(), name="sign-up"),
    path("sign-out/", SignOutView.as_view(), name="sign-out"),
    path("categories/", CategoriesView.as_view(), name="categories"),
    path("catalog/", CatalogView.as_view(), name="catalog"),
    path("products/popular/", PopularProductsView.as_view(), name="products-popular"),
    path("products/limited/", LimitedProductsView.as_view(), name="products-limited"),
    path("sales/", SalesView.as_view(), name="sales"),
    path("banners/", BannersView.as_view(), name="banners"),
    path("product/<int:id>/", ProductDetailView.as_view(), name="product-detail"),
    path("product/<int:id>/review/", ProductReviewView.as_view(), name="product-review"),
    path("basket/", BasketView.as_view(), name="basket"),
    path("orders/", OrdersView.as_view(), name="orders"),
    path("orders/<int:id>/", OrderDetailView.as_view(), name="order-detail"),
    path("orders/<int:id>/confirm/", OrderConfirmView.as_view(), name="order-confirm"),
    path("payment/", PaymentView.as_view(), name="payment"),
    path("profile/", UserProfileView.as_view(), name="profile-get"),
    path("profile/update/", UpdateProfileView.as_view(), name="profile-update"),
    path("profile/password/", ChangePasswordView.as_view(), name="profile-password"),
    path("profile/avatar/", UploadAvatarView.as_view(), name="profile-avatar"),
    path("tags/", TagsListView.as_view(), name="tags-list"),
]
