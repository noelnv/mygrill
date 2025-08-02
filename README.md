# 🔥 MyGrill - Wireless Temperature Monitoring System

*Because checking your grill temperature shouldn't require leaving your chair* 🪑

## What is this?

A Bluetooth-enabled temperature monitoring system that lets you keep tabs on your grill (or any other temperature-sensitive process) from the comfort of your couch. Built with Arduino and Python, this project demonstrates IoT fundamentals, embedded programming, and wireless communication.

## 🚀 The Story

Ever burned a perfectly good steak because you got distracted and forgot to check the temperature? Me too. This project solves that modern tragedy by creating a wireless temperature monitoring system that streams real-time data to your computer.

## 🛠️ Tech Stack

- **Hardware**: Arduino with Grove temperature sensor
- **Communication**: HC-06 Bluetooth module  
- **Backend**: Python with PySerial
- **Embedded**: C++ (Arduino IDE)

## 📡 How It Works

1. **Arduino** reads temperature from a thermistor sensor
2. **Bluetooth module** wirelessly transmits the data
3. **Python script** receives and displays temperature readings
4. **You** get real-time updates without moving from your spot

```
[Thermistor] → [Arduino] → [Bluetooth] → [Python] → [Your Screen]
```

## 🔧 Hardware Setup

- **Pin 10**: Bluetooth TX
- **Pin 11**: Bluetooth RX  
- **Pin A0**: Temperature sensor
- **Bluetooth**: HC-06 module configured as "RandomBot"

## 💻 Software Components

### Arduino Sketches (`/sketches/`)
- `BTTembBroadcast.ino` - Main temperature broadcasting system
- `ConfigureBluetooth.ino` - One-time Bluetooth module setup
- `BluetoothEcho.ino` - Communication testing utility
- `TempTest.ino` - Standalone temperature sensor validation

### Python Client (`/python/bluetooth/`)
- `bluetooth.py` - Serial communication receiver

## 🚦 Quick Start

### 1. Configure Bluetooth Module
```arduino
// Upload ConfigureBluetooth.ino first
// Sets device name to "RandomBot"
// Configures 9600 baud rate
```

### 2. Deploy Temperature Monitor
```arduino
// Upload BTTembBroadcast.ino
// Starts broadcasting temperature data
```

### 3. Start Python Receiver
```bash
cd python/bluetooth
python bluetooth.py
```

### 4. Watch the Magic ✨
```
Current temperature is 23.45
Current temperature is 23.67
Current temperature is 24.12
```

## 🎯 Key Features

- **Wireless monitoring** up to 10m range
- **Real-time data streaming** at 1-second intervals
- **Plug-and-play** Bluetooth configuration
- **Cross-platform** Python receiver
- **Modular design** for easy customization

## 🧪 What I Learned

- **Embedded programming** with Arduino and C++
- **Bluetooth communication** protocols and AT commands
- **Analog sensor interfacing** and calibration
- **Serial communication** between devices
- **Python hardware integration** with PySerial
- **IoT system architecture** and data flow design

## 🔮 Future Enhancements

- [ ] Web dashboard with historical data
- [ ] Mobile app for remote monitoring
- [ ] Multiple sensor support
- [ ] Alert notifications for temperature thresholds
- [ ] Data logging to CSV/database

## 🎓 Educational Value

This project demonstrates:
- **Hardware-software integration**
- **Wireless communication protocols**
- **Embedded systems programming**
- **Real-time data processing**
- **Cross-platform development**

Perfect for anyone learning IoT, embedded systems, or just wanting to build something useful and fun!

---

*Built with ❤️ and a desire to never burn another steak*