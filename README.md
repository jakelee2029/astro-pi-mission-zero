# Astro Pi Mission Zero 2025/26

## Earth Care - Climate Monitoring

This project is a submission for the **Astro Pi Mission Zero 2025/26** challenge. The script runs on the International Space Station (ISS) using a Raspberry Pi with a Sense HAT.

## 🌍 Theme: Earth Care

The program monitors humidity levels in the ISS and displays different pixel art representations of Earth to promote awareness about our planet's climate and ecosystems.

## 🎨 Features

- **Dynamic Display**: Shows three different 8x8 pixel art images based on humidity levels
  - **High Humidity (>50%)**: Lush Earth with rainforests and oceans
  - **Low Humidity (<30%)**: Dry Earth with desert regions
  - **Moderate Humidity (30-50%)**: Balanced Earth with healthy ecosystems

- **Sensor Integration**: Uses the Sense HAT humidity sensor to trigger image changes
- **Messages**: Displays "Earth Care ISS" at start and "Protect Our Planet!" at end

## 📋 Requirements Met

✅ Non-interactive (no user input)  
✅ Runs for exactly 30 seconds  
✅ Uses only Python 3 and `sense_hat` library  
✅ No infinite loops (timer-based control)  
✅ Polite, appropriate messaging  
✅ No personal data or political content  
✅ Focused on Earth Care theme  

## 🚀 Running the Script

### On Raspberry Pi with Sense HAT:
```bash
python3 main.py
```

### Testing on Desktop (requires Sense HAT emulator):
```bash
pip install sense-emu
python3 main.py
```

## 📦 Dependencies

- Python 3.x
- sense_hat library (pre-installed on Astro Pi hardware)

## 📝 License

This project is created for educational purposes as part of the ESA Astro Pi Mission Zero challenge.

## 🌟 About Astro Pi

Astro Pi is an ESA Education project that gives young people the opportunity to write code that runs on the International Space Station. Mission Zero allows participants to display a message for astronauts and take readings from the Sense HAT sensors.

Learn more at: [astro-pi.org](https://astro-pi.org)
