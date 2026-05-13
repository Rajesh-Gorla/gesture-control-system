def start_vm():
    return {"action": "VM Started"}

def stop_vm():
    return {"action": "VM Stopped"}

def restart_vm():
    return {"action": "VM Restarted"}

def shutdown_vm():
    return {"action": "VM Shutdown"}

def increase_cpu():
    return {"action": "CPU Increased"}

def increase_ram():
    return {"action": "RAM Increased"}

def decrease_ram():
    return {"action": "RAM Decreased"}

def take_screenshot():
    return {"action": "Screenshot Taken"}
