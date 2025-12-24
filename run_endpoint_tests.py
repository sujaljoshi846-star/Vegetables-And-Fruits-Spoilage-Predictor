from app import app

with app.test_client() as c:
    print('\n-- /register test --')
    r = c.post('/register', json={'email':'test@example.com','password':'test'})
    print('STATUS', r.status_code)
    print(r.get_data(as_text=True))

    print('\n-- /predict test --')
    r2 = c.post('/predict', json={'email':'test@example.com','temperature':25,'humidity':60,'storageDays':2})
    print('STATUS', r2.status_code)
    print(r2.get_data(as_text=True))
