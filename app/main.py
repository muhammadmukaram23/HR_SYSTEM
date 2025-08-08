from fastapi import FastAPI
# from app.routers import airlines,aircraft_types,countries,cities,airports,routes,flights,flight_schedules,flight_prices,users,passenger_profiles,bookings,booking_items,payment_transactions,user_searches,reviews,promotions,user_sessions
from app.routers import departments
from app.routers import employee
from app.routers import attendance
from app.routers import leaves
from app.routers import payroll
from app.routers import user

app = FastAPI(
    title="Hr_system API",
    description="API for managing HR system operations",
    version="1.0.0"
)


# app.include_router(airlines.router)
app.include_router(departments.router)
app.include_router(employee.router)
app.include_router(attendance.router)
app.include_router(leaves.router)
app.include_router(payroll.router)
app.include_router(user.router)
