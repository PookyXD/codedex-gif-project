import imageio.v3 as iio

filenames = ['dcda590782f92e38b13c517001807036.jpg','c920f119a14334c937606a5a27c494a9.jpg','c9feac5ec9419eb342cafeb26353244e.jpg','51307fa82348b0a1e690d5a3f91df46e.jpg','2238badc6fe3a328f89a3eee6b3efc9b.jpg','809f84f9fa7fb65bd225610e15cf822b.jpg','746b6235e60716c9b94806f40cf7cc64.jpg','49dbc2ba646599d87cf61588b58c1fe0.jpg']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('onepiece.gif', images, duration = 100, loop = 0)
