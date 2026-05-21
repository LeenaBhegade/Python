from __future__ import print_function
import time, os, sys
import transposition_cipher as transCipher
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import pendo_track

def main():
    inputFile = 'Prehistoric Men.txt'
    outputFile = 'Output.txt'
    key = int(input('Enter key: '))
    mode = input('Encrypt/Decrypt [e/d]: ')

    if not os.path.exists(inputFile):
        print('File %s does not exist. Quitting...' % inputFile)
        sys.exit()
    if os.path.exists(outputFile):
        print('Overwrite %s? [y/n]' % outputFile)
        response = input('> ')
        if not response.lower().startswith('y'):
            sys.exit()
            
    startTime = time.time()
    if mode.lower().startswith('e'):
        content = open(inputFile).read()
        translated = transCipher.encryptMessage(key, content)
    elif mode.lower().startswith('d'):
        content = open(outputFile).read()
        translated =transCipher .decryptMessage(key, content)

    outputObj = open(outputFile, 'w')
    outputObj.write(translated)
    outputObj.close()
    
    totalTime = round(time.time() - startTime, 2)

    pendo_track.track("file_cipher_operation_completed", {
        "input_filename": inputFile,
        "output_filename": outputFile,
        "cipher_key": key,
        "operation_mode": "encrypt" if mode.lower().startswith('e') else "decrypt",
        "file_size_chars": len(content),
        "operation_time_seconds": totalTime
    })

    print(('Done (', totalTime, 'seconds )'))
    
if __name__ == '__main__':
    main()
