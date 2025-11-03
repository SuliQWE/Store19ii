from .models import (UserProfile,Category,SubCategory,
                     Product,ProductImage,Review,Cart,CartItem)
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework import status





class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }




class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name']



class ReviewSerializer(serializers.ModelSerializer):
    add_comment=serializers.DateTimeField(format("%d-%m-%Y"))
    user = UserProfileReviewSerializer()

    class Meta:
        model = Review
        fields = ['id', 'user','text','stars','add_comment']

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name','category_image']

class SubCategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ['id','subcategory_name']

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['image']


class ProductListSerializer(serializers.ModelSerializer):
    image=ProductImageSerializer(many=True, read_only=True)
    avg_rating=serializers.SerializerMethodField()
    count_people=serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields =['id','image','product_name','price','product_type','avg_rating','count_peole']

    def avg_rating(self,obj):
        return obj.avg.rating()

    def count_people(self,obj):
        return obj.count_people()


class ProductDetailSerializer(serializers.ModelSerializer):
    image = ProductImageSerializer(many=True, read_only=True)
    sub_category = SubCategoryListSerializer()
    created_date=serializers.DateTimeField(format("%d-%m-%Y %H:%M"))
    reviews = ReviewSerializer(many=True, read_only=True)
    avg_rating=serializers.SerializerMethodField()
    count_people=serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields =['id','product_name','sub_category','image','price','article_number','description','video','product_type','created_date','reviews','avg_rating','count_peole']


    def avg_rating(self,obj):
        return obj.avg.rating()

    def count_people(self,obj):
        return obj.count_people()

class SubCategoryDetailSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(many=True, read_only=True)

    class Meta:
        model = SubCategory
        fields = ['subcategory_name', 'product']

class CategoryDetailSerializer(serializers.ModelSerializer):
    sub_category = SubCategoryListSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['category_name','sub_category']



class CartItemSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    product_id =serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), write_only=True,
                                                   source='product')
    get_total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields =['id','product','product_id','quantity', 'get_total_price']

    def get_total_price(self, obj):
        return obj.get_total_price()

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    get_total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id','user','items', 'get_total_price']

    def get_total_price(self, obj):
        return obj.get_total_price()