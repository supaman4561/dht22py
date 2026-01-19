#!/usr/bin/env python3
import time
import board
import adafruit_dht

# DHT22センサーの初期化
# GPIO 4を使用する場合
dht_device = adafruit_dht.DHT22(board.D4)

# リトライ設定
max_retries = 10
retry_delay = 2  # 秒

success = False

try:
    for attempt in range(max_retries):
        try:
            # センサーから温度と湿度を読み取り
            temperature = dht_device.temperature
            humidity = dht_device.humidity

            if humidity is not None and temperature is not None:
                print(f'Temperature: {temperature:.1f}°C')
                print(f'Humidity: {humidity:.1f}%')
                success = True
                break
            else:
                print(f'Attempt {attempt + 1}/{max_retries}: No data received')

        except RuntimeError as error:
            # DHT22は読み取りエラーがよく起こる
            print(f'Attempt {attempt + 1}/{max_retries}: {error.args[0]}')

        # 次の試行まで待機
        if attempt < max_retries - 1:
            time.sleep(retry_delay)

    if not success:
        print('Failed to read sensor data after all retries')

except Exception as error:
    dht_device.exit()
    raise error

finally:
    dht_device.exit()
