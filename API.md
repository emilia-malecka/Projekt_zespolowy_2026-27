# Kontrakt API - Dziennik Podróży

## 1. Autoryzacja
Wszystkie endpointy poza rejestracją i logowaniem wymagają nagłówka: `Authorization: Bearer <token>`

### Rejestracja
* **URL:** `POST /api/auth/register/`
* **Body (JSON):** `{"username": "jan", "password": "123", "email": "jan@test.pl"}`
* **Sukces:** `201 Created`

### Logowanie (Pobranie tokena)
* **URL:** `POST /api/auth/login/`
* **Body (JSON):** `{"username": "jan", "password": "123"}`
* **Sukces:** `200 OK`, Zwraca: `{"access": "<jwt_token>", "refresh": "<jwt_token>"}`

## 2. Podróże
### Pobranie listy podróży użytkownika
* **URL:** `GET /api/trips/`
* **Sukces:** `200 OK`, Zwraca: 
```json
[
  {
    "id": 1,
    "title": "Wakacje 2026",
    "start_date": "2026-07-01",
    "end_date": "2026-07-14"
  }
]