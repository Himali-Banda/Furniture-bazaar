import re
import requests

base = 'http://127.0.0.1:8000'
s = requests.Session()

print('GET /login/')
r = s.get(base + '/login/')
print('status', r.status_code)
if r.status_code != 200:
    raise SystemExit('Login page failed')

csrf = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', r.text)
if not csrf:
    raise SystemExit('CSRF token not found on login page')
tok = csrf.group(1)
print('csrf token found')

print('POST /login/')
r = s.post(
    base + '/login/',
    data={
        'username': 'admin',
        'password': 'admin123',
        'csrfmiddlewaretoken': tok,
    },
    headers={'Referer': base + '/login/'},
)
print('status', r.status_code, 'url', r.url)
if r.status_code >= 400:
    raise SystemExit('Login POST failed')

print('GET /cart/add/7/')
r = s.get(base + '/cart/add/7/')
print('status', r.status_code, 'url', r.url)

print('GET /cart/cart-detail/')
r = s.get(base + '/cart/cart-detail/')
print('status', r.status_code)
match = re.search(r'RS\.\s*([0-9]+)', r.text)
amt = match.group(1) if match else '0'
print('detected amount', amt)

csrf_cart = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', r.text)
if not csrf_cart:
    raise SystemExit('CSRF token not found on cart detail page')
tok_cart = csrf_cart.group(1)
print('cart page csrf token found')

print('POST /cart/checkout/')
r = s.post(
    base + '/cart/checkout/',
    data={'amout': amt, 'csrfmiddlewaretoken': tok_cart},
    headers={'Referer': base + '/cart/cart-detail/'},
)
print('status', r.status_code)
if r.status_code >= 400:
    raise SystemExit('Checkout POST failed')

order_match = re.search(r'name="order_id" value="([^"]*)"', r.text)
payment_match = re.search(r'name="payment" value="([^"]*)"', r.text)
order_id = order_match.group(1) if order_match else ''
payment_value = payment_match.group(1) if payment_match else ''
print('order_id:', order_id)
print('payment len:', len(payment_value))

csrf2 = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', r.text)
if csrf2:
    tok = csrf2.group(1)

print('POST /cart/checkout/placeorder')
r = s.post(
    base + '/cart/checkout/placeorder',
    data={
        'firstname': 'Test',
        'lastname': 'User',
        'contry': 'India',
        'address': '123 Test Street',
        'city': 'TestCity',
        'state': 'TestState',
        'postcode': '123456',
        'phone': '9876543210',
        'email': 'admin@example.com',
        'amout': amt,
        'order_id': order_id,
        'payment': payment_value,
        'payment_method': 'netbanking',
        'csrfmiddlewaretoken': tok,
    },
    headers={'Referer': base + '/cart/checkout/'},
)
print('status', r.status_code)
print('response snippet:')
print(r.text[:1000])
