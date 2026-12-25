import time
import functools
def main():
    probe_status = launch_probe("Mars")
    print(probe_status)
    deploy_satellite("LEO", 550)
    deploy_satellite(orbit_type="geostationary", altitude_km=35786)


def mission_timer(base_fn):
    @functools.wraps(base_fn)
    def enhanced_fn(*args, **kwargs):
        start_time=time.time()
        print("Starting launcher")
        print("3...")
        time.sleep(1)
        print("2...")
        time.sleep(1)
        print("1...")
        time.sleep(1)
        result=base_fn(*args, **kwargs)
        end_time=time.time()
        print(f"Mission duration: {end_time-start_time}")
        return result
        
    return enhanced_fn

@mission_timer
def launch_probe(target):
    print(f"Launching probe towards {target}")
    return f"Probe successfully en route to {target}."


@mission_timer
def deploy_satellite(orbit_type, altitude_km):
    print(f"Deploying satellite into {orbit_type} at {altitude_km} km...")
    time.sleep(2)

if __name__=="__main__":
    main()