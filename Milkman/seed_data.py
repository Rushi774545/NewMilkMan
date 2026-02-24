# helper script to populate database with initial data
from users.models import User
from customer.models import Customer
from category.models import Category
from product.models import Product
from subscription.models import Subscription

def run():
    # create sample categories
    cats = ['Milk', 'Cream', 'Cheese']
    for name in cats:
        Category.objects.get_or_create(name=name)

    # create sample products
    milk_cat = Category.objects.get(name='Milk')
    cream_cat = Category.objects.get(name='Cream')
    cheese_cat = Category.objects.get(name='Cheese')

    Product.objects.get_or_create(
        name='Whole Milk',
        category=milk_cat,
        defaults={'description': 'Full fat milk', 'price': 3.99},
    )
    Product.objects.get_or_create(
        name='Skimmed Milk',
        category=milk_cat,
        defaults={'description': 'Low fat milk', 'price': 2.99},
    )
    Product.objects.get_or_create(
        name='Heavy Cream',
        category=cream_cat,
        defaults={'description': 'Rich cream', 'price': 4.50},
    )
    Product.objects.get_or_create(
        name='Cheddar Cheese',
        category=cheese_cat,
        defaults={'description': 'Aged cheddar', 'price': 5.25},
    )

    # create a user and customer
    u, created = User.objects.get_or_create(
        username='john', defaults={'email': 'john@example.com'}
    )
    if created:
        u.set_password('password123')
        u.save()
    cust, _ = Customer.objects.get_or_create(
        user=u, defaults={'address': '123 Main St', 'phone': '555-1234'}
    )

    # create a subscription
    prod = Product.objects.first()
    if prod:
        Subscription.objects.get_or_create(customer=cust, product=prod)

    print('Seeding complete')


if __name__ == '__main__':
    run()
