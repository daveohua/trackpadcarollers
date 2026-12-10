import tkinter as tk

from winrt.windows.devices.haptics import InputHapticsManager

def send_haptic():
    try:
        if not InputHapticsManager.is_supported():
            result.set("Haptics aren't supported on this system.")
            return

        manager = InputHapticsManager.get_for_current_thread()
        sent = manager.try_send_haptic_waveform(0, 0)
        result.set("Sent." if sent else "No haptic feedback was sent.")
    except OSError as e:
        result.set(f"Couldn't access haptics: {e}")

root = tk.Tk()
root.title("Haptics test")

result = tk.StringVar(value="Click to try haptics")
tk.Button(root, text="Send haptic", command=send_haptic).pack(padx=20, pady=10)
tk.Label(root, textvariable=result).pack(padx=20, pady=10)

root.mainloop()