
class DBSession:
    def __init__(self):
        self.transaction = None

    def begin(self):
        self.transaction = "Transaction started"
        print(self.transaction)

    def commit(self):
        self.transaction = "Transaction committed"
        print(self.transaction)

    def rollback(self):
        self.transaction = "Transaction rolled back"
        print(self.transaction)
        

from contextlib import contextmanager

@contextmanager
def create_session_with_transaction():
    session = DBSession()
    session.begin()
    try:
        yield session
        session.commit()
    except Exception as e:
        session.rollback()
        raise e
    finally:
        print("Session closed")

def save_book(book):
    with create_session_with_transaction() as session:
        print(f"Saving book: {book}")
        # Simulate saving book
        if book == "Bad Book":
            raise ValueError("Failed to save book")
        print(f"Book '{book}' saved successfully")

def test_transaction_wrap():
    print("=== Test 1: Successful transaction ===")
    try:
        save_book("Good Book")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n=== Test 2: Failed transaction ===")
    try:
        save_book("Bad Book")
    except Exception as e:
        print(f"Error: {e}")

# if __name__ == "__main__":
#     test_transaction_wrap()