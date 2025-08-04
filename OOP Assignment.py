"""
OOP Assignment - Activities 1 & 2
Assignment 1: Smartphone class with a specialized GamingPhone subclass
Activity 2: Polymorphism demo with different Animal types
"""

# ================================
# ASSIGNMENT 1: SMARTPHONE CLASS 
# ================================
class Smartphone:
    """A general smartphone with storage, battery, and app functions."""
    
    def __init__(self, brand, model, storage_gb):
        # Basic phone information
        self._brand = brand
        self._model = model
        self._storage_gb = storage_gb

        # Initial status
        self._used_storage = 0
        self._battery = 100  # Battery starts full
        self._installed_apps = []  # Empty app list

    @property
    def available_storage(self):
        """Returns remaining storage space in GB."""
        return self._storage_gb - self._used_storage

    def install_app(self, app_name, size_gb):
        """Install an app if there’s enough space and it’s not already installed."""
        if size_gb > self.available_storage:
            return f"❌ Not enough space! Need {size_gb - self.available_storage:.1f}GB more."

        if app_name in self._installed_apps:
            return "⚠️ That app is already installed."

        self._installed_apps.append(app_name)
        self._used_storage += size_gb
        return f"✅ {app_name} installed successfully ({size_gb}GB)."

    def uninstall_app(self, app_name):
        """Remove an app and free up storage."""
        if app_name not in self._installed_apps:
            return "❌ That app isn't installed."

        self._installed_apps.remove(app_name)
        self._used_storage -= 1  # Assume all apps take 1GB when removed
        return f"🗑️ {app_name} has been removed."

    def use_app(self, app_name, minutes):
        """Simulate using an app, which drains the battery."""
        drain = minutes * 0.5  # Each minute uses 0.5% battery

        if drain > self._battery:
            self._battery = 0
            return "🪫 Battery died while using the app!"

        self._battery -= drain
        return f"📱 Used {app_name} for {minutes} mins. Battery at {self._battery:.1f}%."

    def charge(self, minutes):
        """Charge the phone. Each minute adds 1% battery."""
        self._battery = min(100, self._battery + minutes)
        return f"🔌 Charged for {minutes} mins. Battery now at {self._battery}%."

    def __str__(self):
        return (f"{self._brand} {self._model} | "
                f"Used Storage: {self._used_storage}/{self._storage_gb}GB | "
                f"Battery: {self._battery:.1f}%")


# ================================
# GAMING PHONE SUBCLASS 🎮
# ================================
class GamingPhone(Smartphone):
    """A smartphone with gaming features and advanced battery drain logic."""
    
    def __init__(self, brand, model, storage_gb, gpu_model):
        super().__init__(brand, model, storage_gb)
        self._gpu_model = gpu_model
        self._gaming_mode = False  # Off by default

    def toggle_gaming_mode(self):
        """Turn gaming mode on or off for better performance (more battery drain)."""
        self._gaming_mode = not self._gaming_mode
        status = "ON ⚡" if self._gaming_mode else "OFF"
        return f"🕹️ Gaming mode is now {status}."

    def use_app(self, app_name, minutes):
        """Override: Battery drains faster when gaming mode is on and playing games."""
        if "game" in app_name.lower() and self._gaming_mode:
            drain_rate = 1.2  # Heavy usage
        else:
            drain_rate = 0.7  # Moderate usage

        drain = minutes * drain_rate

        if drain > self._battery:
            self._battery = 0
            return "🎮⚡ Battery drained during gameplay!"

        self._battery -= drain
        return (f"🎮 Played {app_name} for {minutes} mins "
                f"(Drain rate: {drain_rate}/min). Battery: {self._battery:.1f}%.")

    def __str__(self):
        return f"{super().__str__()} | GPU: {self._gpu_model}"


# ================================
# ACTIVITY 2: ANIMAL POLYMORPHISM 🐾
# ================================
class Animal:
    """A generic animal. Subclasses should override movement."""
    
    def move(self):
        raise NotImplementedError("Each animal moves differently!")

    def speak(self):
        return "Makes a sound."


class Dog(Animal):
    def move(self):
        return "🐕 Runs on four legs."

    def speak(self):
        return "Woof! Woof!"


class Bird(Animal):
    def move(self):
        return "🦅 Flies through the sky."

    def speak(self):
        return "Chirp! Chirp!"


class Fish(Animal):
    def move(self):
        return "🐟 Swims in the water."

    def speak(self):
        return "Blub... Blub..."


# ================================
# RUN DEMO
# ================================
if __name__ == "__main__":
    print("=" * 50)
    print("ACTIVITY 1: SMARTPHONE DEMO")
    print("=" * 50)

    # Regular phone demo
    pixel = Smartphone("Google", "Pixel 8", 128)
    print(pixel.install_app("Spotify", 1.5))
    print(pixel.install_app("YouTube", 2.3))
    print(pixel.use_app("Spotify", 45))
    print(pixel.uninstall_app("YouTube"))
    print(pixel.charge(30))
    print(f"\nPhone Status: {pixel}\n")

    # Gaming phone demo
    rog = GamingPhone("ASUS", "ROG Phone 7", 256, "Adreno 740")
    print(rog.toggle_gaming_mode())
    print(rog.install_app("Genshin Impact", 25))
    print(rog.use_app("Genshin Impact", 60))
    print(rog.install_app("Camera", 1.2))
    print(rog.use_app("Camera", 30))
    print(f"\nGaming Phone Status: {rog}\n")

    print("=" * 50)
    print("ACTIVITY 2: POLYMORPHISM - ANIMALS")
    print("=" * 50)

    animals = [Dog(), Bird(), Fish()]

    for animal in animals:
        print(animal.move())
        print(animal.speak())
        print("-" * 30)

    print("\nMovement Showcase:")
    for i, animal in enumerate(animals, 1):
        print(f"Animal {i}: {animal.move()}")
