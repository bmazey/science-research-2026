import esptool

if __name__ == '__main__':
    print('connect!')

    # TODO use bash to detect connected port $ ls /dev/tty*
    # esptool.util.FatalError: Could not open /dev/ttyUSB0, the port is busy or doesn't exist.
    # ([Errno 2] could not open port /dev/ttyUSB0: [Errno 2] No such file or directory: '/dev/ttyUSB0')

    loader = esptool.detect_chip()
    loader.read_mac()
    # esptool.erase_flash()