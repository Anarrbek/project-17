import pygame
import os

# Инициализация pygame
pygame.init()

# Настройки экрана
SCREEN_WIDTH = 800
SCREEN_HEIGHT = int(SCREEN_WIDTH * 0.8)

# Настройка FPS
clock = pygame.time.Clock()
FPS = 60

# Создание окна
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Shooter')


class Soldier(pygame.sprite.Sprite):
    def __init__(self, x, y, scale):
        pygame.sprite.Sprite.__init__(self)
        try:
            img = pygame.image.load(os.path.join('..', 'images', 'player', 'Idle', '0.png'))
            self.image = pygame.transform.scale(img, (int(img.get_width() * scale), int(img.get_height() * scale)))
        except:
            # Создаем замещающее изображение если файл не найден
            self.image = pygame.Surface((50, 50))
            self.image.fill((255, 0, 0))  # Красный цвет для отладки
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        
        # Добавляем параметры движения
        self.speed = 5
        self.direction = 1  # 1 для правого направления, -1 для левого
        
    def move(self):
        # Получаем состояние клавиш
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:  # Движение влево
            self.rect.x -= self.speed
            self.direction = -1
        if keys[pygame.K_d]:  # Движение вправо
            self.rect.x += self.speed
            self.direction = 1
            
    def draw(self):
        screen.blit(self.image, self.rect)



player = Soldier(200, 200, 3)
player2 = Soldier(400, 200, 3)



# Игровой цикл
run = True
while run:
    # Устанавливаем FPS
    clock.tick(FPS)
    
    # Очищаем экран
    screen.fill((144, 201, 120))  # Заполняем фон светло-зеленым цветом
    
    # Обновляем и отрисовываем игроков
    player.move()
    player2.move()
    player.draw()
    player2.draw()

    # Обработка событий
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False

    # Обновляем экран
    pygame.display.update()

# Завершаем игру
pygame.quit()