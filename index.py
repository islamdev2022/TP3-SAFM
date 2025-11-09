import cv2

def string_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)

def encode_message_in_frame(frame, message_bits, bit_index):
    height, width, _ = frame.shape
    total_pixels = height * width
    bits_encoded = 0

    for i in range(width):
        for j in range(height):
            if bit_index >= len(message_bits):
                break
            
            y = i // width
            x = i % width
            
            blue_channel = frame[y, x, 0]
            blue_channel = (blue_channel & ~1) | int(message_bits[bit_index])
            frame[y, x, 0] = blue_channel
            
            bit_index += 1
            bits_encoded += 1

    return frame, bit_index, bits_encoded

def extract_frames(video_path, message):
    video_capture = cv2.VideoCapture(video_path)
    
    if not video_capture.isOpened():
        print(f"Error: Could not open video file '{video_path}'")
        return
    
    fps = video_capture.get(cv2.CAP_PROP_FPS)
    total_frames = int(video_capture.get(cv2.CAP_PROP_FRAME_COUNT))
    out = cv2.VideoWriter('output.avi', cv2.VideoWriter_fourcc(*'XVID'), fps, (int(video_capture.get(cv2.CAP_PROP_FRAME_WIDTH)), int(video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT))))
    
    print(f"Video FPS: {fps}")
    print(f"Total frames: {total_frames}")
    
    frame_count = 0
    
    while True:
        success, frame = video_capture.read()
        
        if not success:
            break
        
        out.write(frame)
        
        if frame_count < 30:
            cv2.imshow('Video', frame)
        
        if cv2.waitKey(25) & 0xFF == ord('q'):
            break
        
        frame_count += 1
    
    out.release()
    video_capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    video_path = "C:\\Users\\Hassiba Informatique\\Videos\\Screen Recordings\\bettercap.mp4"
    message = "very_secret_message_please_hide_it"
    message += "#"
    
    bits = string_to_binary(message)
    extract_frames(video_path, bits)
