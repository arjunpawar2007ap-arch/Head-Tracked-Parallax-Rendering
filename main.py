import cv2
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

cap = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

SCREEN_W, SCREEN_H = 1000, 800

pygame.init()
pygame.display.set_mode((SCREEN_W, SCREEN_H), DOUBLEBUF | OPENGL)
pygame.display.set_caption("Anchored Base Parallax Cube")

glMatrixMode(GL_PROJECTION)
glLoadIdentity()
gluPerspective(70, SCREEN_W / SCREEN_H, 0.1, 50.0)

glMatrixMode(GL_MODELVIEW)
glEnable(GL_DEPTH_TEST)


edges = (
    (0,1),(1,2),(2,3),(3,0),     
    (4,5),(5,6),(6,7),(7,4),     
    (0,4),(1,5),(2,6),(3,7)      
)
def get_vertices(cam_x, cam_y):
    depth = 2.8   

    return (
        ( 1,  1, -5),
        ( 1, -1, -5),
        (-1, -1, -5),
        (-1,  1, -5),

        ( 1 + cam_x*depth,  1 - cam_y*depth,  1),
        ( 1 + cam_x*depth, -1 - cam_y*depth,  1),
        (-1 + cam_x*depth, -1 - cam_y*depth,  1),
        (-1 + cam_x*depth,  1 - cam_y*depth,  1),
    )

def draw_cube(vertices):
    glBegin(GL_LINES)
    for edge in edges:
        for v in edge:
            glVertex3fv(vertices[v])
    glEnd()

clock = pygame.time.Clock()
cam_x, cam_y = 0.0, 0.0


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            cap.release()
            pygame.quit()
            quit()

    
    ret, frame = cap.read()
    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.2, 5)

        if len(faces) > 0:
            x, y, w, h = faces[0]
            cx = x + w / 2
            cy = y + h / 2
            fh, fw = frame.shape[:2]

            cam_x = (cx - fw / 2) / (fw / 2)
            cam_y = (cy - fh / 2) / (fh / 2)

   
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    glTranslatef(0, 0, -6)  
    verts = get_vertices(cam_x, -cam_y)

    draw_cube(verts)

    pygame.display.flip()
    clock.tick(60)
