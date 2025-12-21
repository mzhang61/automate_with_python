from PIL import Image

adIm = Image.open('ad1.png')
adIm.rotate(5).save('rotated5.png')
adIm.rotate(6, expand=True).save('rotated6_expanded.png')

adIm.transpose(Image.FLIP_LEFT_RIGHT).save('horizontal_flip.png')
adIm.transpose(Image.FLIP_TOP_BOTTOM).save('vertical_flip.png')
'''
adIm.rotate(90).save('rotated90.png')
adIm.rotate(180).save('rotated180.png')
adIm.rotate(270).save('rotated270.png')
'''
