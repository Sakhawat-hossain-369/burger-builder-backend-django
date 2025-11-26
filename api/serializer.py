from rest_framework import serializers
from api.models import User, Order, Ingredient, CustomerDetail


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True,
                                     required=True,
                                     style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['id', 'email', 'password']

    def create(self, validated_data):
        email = validated_data['email']
        password = validated_data['password']
        user = User.objects.create_user(email, password)
        return user


class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = '__all__'


class CustomerDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerDetail
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    ingredients = IngredientSerializer()
    customer = CustomerDetailSerializer()

    class Meta:
        model = Order
        fields = '__all__'

    def create(self, validated_data):
        ingredients_data = validated_data.pop('ingredients')
        customer_data = validated_data.pop('customer')

        # create Ingredient and CustomerDetail first
        ingredient_obj = Ingredient.objects.create(**ingredients_data)
        customer_obj = CustomerDetail.objects.create(**customer_data)

        # then create the order with them
        order = Order.objects.create(
            ingredients=ingredient_obj,
            customer=customer_obj,
            **validated_data
        )

        return order

# class OrderSerializer(serializers.ModelSerializer):
#     ingredients = IngredientSerializer()
#     customer = CustomerDetailSerializer()


#     class Meta:
#         model = Order
#         fields = '__all__'

#     def create(self, validated_data):
#         ingredients = validated_data["ingredients"]
#         customer = validated_data["customer"]
#         price = validated_data["price"]
#         orderTime = validated_data["orderTime"]
#         user = validated_data["user"]

#         order, created = Order.objects.update_or_create(
#             ingredients=IngredientSerializer.create(
#                 IngredientSerializer(), ingredients),
#             customer=CustomerDetailSerializer.create(
#                 CustomerDetailSerializer(), customer),
#             price=price,
#             orderTime=orderTime,
#             user=user

#         )
#         return order

       # order = Order.objects.update_or_create(
        #     ingredients=IngredientSerializer.create(
        #         IngredientSerializer(), ingredients),
        #     customer=CustomerDetailSerializer.create(
        #         CustomerDetailSerializer(), customer),
        #     price=price,
        #     date=date,
        #     user=user

    # def create(self, validated_data):
    #     ingredient_data = validated_data.pop('ingredients')
    #     customer_data = validated_data.pop('customer')

    #     ingredient_obj = Ingredient.objects.get_or_create(**ingredient_data)
    #     customer_obj = CustomerDetail.objects.get_or_create(**customer_data)

    #     order, created = Order.objects.update_or_create(
    #         ingredients=ingredient_obj,
    #         customer=customer_obj,
    #         defaults=validated_data,

    #     )
    #     return order
