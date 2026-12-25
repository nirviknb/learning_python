import time
from datetime import datetime, timedelta
def timer_dec(base_fn):
    def enhanced_fn(*args, **kwargs):
        start_time=time.time()
        result=base_fn(*args, **kwargs)
        end_time=time.time()
        print(f"Task time : {end_time-start_time}")
        return result
    return enhanced_fn

@timer_dec
def brew_tea(tea_type, steep_time):
    print("Starting {tea_type} brewing")
    time.sleep(steep_time)
    print(f"{tea_type} is ready")

@timer_dec
def make_matcha():
    print("Making matcha...")
    time.sleep(1)
    print("Matcha is ready")
    return f"Drink matcha before {datetime.now()+ timedelta(minutes=30)}"

brew_tea(tea_type="green", steep_time=1)
print(make_matcha())