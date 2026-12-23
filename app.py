# Median Filter

# import cv2
# img = cv2.imread("medium_filter.jpeg")
# denoisimg = cv2.medianBlur(img , ksize=9)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , denoisimg)
# cv2.imwrite("newimg.png" , denoisimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# Brightness

# import cv2
# img = cv2.imread("image.jpeg")
# newimg = cv2.convertScaleAbs(img , alpha= 2, beta=100)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# Translation 

# import cv2
# import numpy as np
# img = cv2.imread("image.jpeg")
# r , c = img.shape[:2]
# tx = 100
# ty = 50
# matraix = np.float32([[1 , 0 , tx],[0 , 1 , ty]])
# newimg = cv2.warpAffine(img , matraix , (c , r))
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# Rotation

# import cv2
# import imutils
# img = cv2.imread("image.jpeg")
# newimg = imutils.rotate(img , 180)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# Resize
# import cv2
# img = cv2.imread("image.jpeg")
# r , c = img.shape[:2]
# newR= int(r * 0.5)
# newC= int(c * 0.5)
# newimg = cv2.resize(img , (newC , newR))
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# 8 -> 24bit
# import cv2
# img = cv2.imread("image.jpeg" , cv2.IMREAD_GRAYSCALE)
# rgbimg = cv2.cvtColor(img , cv2.COLOR_GRAY2RGB)
# rgbimg[:,:,0]=0
# rgbimg[:,:,1]=0
# newimg = cv2.cvtColor(rgbimg , cv2.COLOR_RGB2BGR)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# 24 -> 8bit

# import cv2
# img = cv2.imread("image.png")
# newimg = cv2.cvtColor(img , cv2.COLOR_BGR2GRAY)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# HSV Hue
# import cv2
# img = cv2.imread("image.jpeg")
# hsvImg = cv2.cvtColor(img , cv2.COLOR_BGR2HSV)
# hueShift = 150
# hue_channel = hsvImg[: , : , 0]
# hue_channel = (hue_channel + hueShift) % 100
# hsvImg[: , : , 0] = hue_channel
# newimg = cv2.cvtColor(hsvImg , cv2.COLOR_HSV2BGR)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# HSV Saturation

# import cv2
# import numpy as np
# img = cv2.imread("image.jpeg")
# hsvImg = cv2.cvtColor(img , cv2.COLOR_BGR2HSV)
# SaturationShift = 1.5
# Saturation_channel = hsvImg[: , : , 1]
# Saturation_channel = np.clip(Saturation_channel * SaturationShift , 0 , 255)
# hsvImg[: , : , 1] = Saturation_channel
# newimg = cv2.cvtColor(hsvImg , cv2.COLOR_HSV2BGR)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()




# HSV value

# import cv2
# import numpy as np
# img = cv2.imread("image.jpeg")
# hsvImg = cv2.cvtColor(img , cv2.COLOR_BGR2HSV)
# valueShift = 50
# value_channel = hsvImg[: , : , 2]
# value_channel = np.clip(value_channel + valueShift , 0 , 255)
# hsvImg[: , : , 2] = value_channel
# newimg = cv2.cvtColor(hsvImg , cv2.COLOR_HSV2BGR)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()




# TV
# import cv2
# from skimage.restoration import denoise_tv_chambolle
# img = cv2.imread("image.jpeg")
# newimg = denoise_tv_chambolle(img , weight=0.9)
# cv2.imshow("Oraginal Img" , img)
# cv2.imshow("denoisimg Img" , newimg)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# RLE encoding

# def RLE(data):
#     encoding = ""
#     prev_pixel = ""
#     count = 1

#     if len(data) == 0:
#         return ""

#     for pixel in data:
#         if pixel != prev_pixel:
#             if prev_pixel != "":
#                 encoding += str(count) + "("+ str(prev_pixel) +")"

#             prev_pixel = pixel
#             count = 1


#         else:
#             count+=1
#     encoding += str(count) + "("+ str(prev_pixel) +")"
#     return encoding

# import cv2
# img = cv2.imread("image.png" , cv2.IMREAD_GRAYSCALE)
# data = img.flatten()
# print("Before :" , len(data))
# print("After :" , len(RLE(data)))       


# Wiener filter 
# import cv2
# import numpy as np
# import scipy.io.wavfile as wavfile
# from scipy.signal import wiener

# fs , noisesignal = wavfile.read("noisy_audio.wav")

# noisesignal = noisesignal / np.max(np.abs(noisesignal))
# filter = wiener(noisesignal , noise=1e-1)
# filter = (filter * 32767).astype(np.int16)
# wavfile.write("filter.wav" , fs , filter)



# LBP
# import cv2
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern
# img = cv2.imread("image.jpeg" , cv2.IMREAD_GRAYSCALE)
# lbp = local_binary_pattern(img , 8 , 1 , method="uniform")

# plt.subplot(131)
# plt.imshow(img , cmap="gray")
# plt.title("Orginal Img")

# plt.subplot(132)
# plt.imshow(lbp , cmap="gray")
# plt.title("lbp Img")

# plt.subplot(133)
# plt.hist(lbp.ravel() , bins=range(11))
# plt.title("hist Img")

# plt.show()


# الرسم
# import cv2
# import numpy as np
# img = np.ones((500 , 500 , 3) , dtype=np.uint8) * 255
# cv2.circle(img=img , center=(250 , 250) , radius=100 , color=(0 , 0 , 255) , thickness=5)
# cv2.rectangle(img , (200 , 100) , (300 , 200) , color=(0,0,255) , thickness=5 )
# cv2.rectangle(img , (250 , 150) , (350 , 250) , color=(0,0,255) , thickness=5 )


# cv2.rectangle(img , (360 , 260) , (460 , 360) , color=(0,0,255) , thickness=5 )
# cv2.line(img , (360 , 260) , (460 , 360) , color=(0,0,255) , thickness=5)
# cv2.line(img , (400 , 260) , (400 , 360) , color=(0,0,255) , thickness=5)


# cv2.line(img , (200 , 100) , (250 , 150) , color=(0,0,255) , thickness=5)
# cv2.line(img , (300 , 100) , (350 , 150) , color=(0,0,255) , thickness=5)

# cv2.line(img , (200 , 200) , (250 , 250) , color=(0,0,255) , thickness=5)
# cv2.line(img , (300 , 200) , (350 , 250) , color=(0,0,255) , thickness=5)

# cv2.line(img , (200 , 50) , (150 , 100) , color=(0,0,255) , thickness=5)
# cv2.line(img , (200 , 50) , (250 , 100) , color=(0,0,255) , thickness=5)
# cv2.line(img , (150 , 100) , (250 , 100) , color=(0,0,255) , thickness=5)

# center = (img.shape[1] // 2 , img.shape[0] // 2)
# matrix = cv2.getRotationMatrix2D(center , 45 , 1.0)
# newimg = cv2.warpAffine(img , matrix , (img.shape[1] , img.shape[0]))

# cv2.imshow("img" , img)
# cv2.imshow("newimg" , newimg)

# cv2.waitKey(0)
# cv2.destroyAllWindows()


# Libraries
# import cv2
# import numpy as np
# import imutils
# import matplotlib.pyplot as plt
# import scipy
# import skimage

# Install Libraries
# pip install opencv-python numpy imutils matplotlib scipy scikit-image
