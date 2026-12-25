import time
def timer_dec(base_fn):
    def enhanced_fn():
        start_time=time.time()
        base_fn()
        end_time=time.time()
        print(f"Task time:{end_time-start_time} seconds")
    return enhanced_fn()

@timer_dec
def brew_tea(tea_type, sleep_time):
    print(f"Starting {tea_type} brew...")
    time.sleep(sleep_time)
    print("Tea ready!")

@timer_dec
def make_matcha():
    print(f"Creating matcha...")
    time.sleep(1)
    print(f"Matcha has been prepared")

brew_tea("green", 1)
make_matcha()