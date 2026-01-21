from database import engine, SessionLocal
from models import Base, User, Product, Order

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully")

def insert_sample_data():
    session = SessionLocal()

    user = User(name="John Doe", email="john@example.com")
    product1 = Product(name="Laptop", price=800.00, stock=10)
    product2 = Product(name="Headphones", price=50.00, stock=50)

    session.add_all([user, product1, product2])
    session.commit()

    order = Order(user_id=user.id, total_amount=850.00)
    session.add(order)
    session.commit()

    session.close()
    print("Sample data inserted")

def fetch_data():
    session = SessionLocal()

    users = session.query(User).all()
    products = session.query(Product).all()
    orders = session.query(Order).all()

    print("\nUsers:")
    for u in users:
        print(u.id, u.name, u.email)

    print("\nProducts:")
    for p in products:
        print(p.id, p.name, p.price, p.stock)

    print("\nOrders:")
    for o in orders:
        print(o.id, o.user_id, o.total_amount, o.created_at)

    session.close()

if __name__ == "__main__":
    create_tables()
    insert_sample_data()
    fetch_data()