#include <SDL2/SDL.h>
#include <SDL2/SDL_image.h>

typedef struct {
    float x, y;          // position
    float speed;         // movement speed
    int width, height;   // size
    int health;
    SDL_Texture *sprite;
    SDL_Rect src;        // current frame on sprite sheet
} Player;

// Create player
Player Player_Create(SDL_Renderer *renderer, const char *spritePath) {
    Player p;
    p.x = 100;
    p.y = 100;
    p.speed = 16.0f;
    p.width = 64;
    p.height = 64;
    p.health = 100;
    p.sprite = IMG_LoadTexture(renderer, spritePath);
    p.src = (SDL_Rect){0, 0, 64, 64};
    return p;
}

// Handle input/movement
void Player_Update(Player *p, float deltaTime) {
    const Uint8 *keys = SDL_GetKeyboardState(NULL);

    if (keys[SDL_SCANCODE_W]) p->y -= p->speed * deltaTime;
    if (keys[SDL_SCANCODE_S]) p->y += p->speed * deltaTime;
    if (keys[SDL_SCANCODE_A]) p->x -= p->speed * deltaTime;
    if (keys[SDL_SCANCODE_D]) p->x += p->speed * deltaTime;
}

// Draw player
void Player_Draw(Player *p, SDL_Renderer *renderer) {
    SDL_Rect dest = {(int)p->x, (int)p->y, p->width, p->height};
    SDL_RenderCopy(renderer, p->sprite, &p->src, &dest);
}

// Cleanup
void Player_Destroy(Player *p) {
    SDL_DestroyTexture(p->sprite);
}

int main() {
	Uint32 lastTime = SDL_GetTicks();
    SDL_Init(SDL_INIT_VIDEO);
    IMG_Init(IMG_INIT_PNG);

    SDL_Window *window = SDL_CreateWindow("My Game",
        SDL_WINDOWPOS_CENTERED, SDL_WINDOWPOS_CENTERED,
        640, 480, SDL_WINDOW_SHOWN);

    SDL_Renderer *renderer = SDL_CreateRenderer(window, -1, SDL_RENDERER_ACCELERATED);

    Player player = Player_Create(renderer, "../Assets/sprite.png");

    int running = 1;
    SDL_Event event;
    while (running) {
        while (SDL_PollEvent(&event))
            if (event.type == SDL_QUIT) running = 0;

		Uint32 currentTime = SDL_GetTicks();
		float deltaTime = (currentTime - lastTime) / 1000.0f; 
		lastTime = currentTime;
		
        Player_Update(&player,deltaTime);

        SDL_SetRenderDrawColor(renderer, 0, 0, 0, 255);
        SDL_RenderClear(renderer);

        Player_Draw(&player, renderer);

        SDL_RenderPresent(renderer);
    }

    Player_Destroy(&player);
    SDL_DestroyRenderer(renderer);
    SDL_DestroyWindow(window);
    IMG_Quit();
    SDL_Quit();
    return 0;
}
