
import csv

# Create a comprehensive checklist for the assignment
checklist_data = [
    ["No", "Tahap", "Subtask", "Status", "Keterangan"],
    ["1", "Instalasi Tools", "Install Unity Hub", "✓", "Unity Hub sebagai manager"],
    ["1.1", "Instalasi Tools", "Install Unity Editor 2021.3 LTS", "✓", "Versi stable untuk production"],
    ["1.2", "Instalasi Tools", "Install Visual Studio Community", "✓", "Untuk scripting C#"],
    ["1.3", "Instalasi Tools", "Setup Piskel (Web/Desktop)", "✓", "Untuk membuat sprite"],
    ["2", "Karakter Design", "Buat karakter dengan Piskel (32x32 atau 64x64)", "✓", "Original character design"],
    ["2.1", "Karakter Design", "Buat animasi Idle (3-4 frames)", "✓", "Breathing atau slight movement"],
    ["2.2", "Karakter Design", "Buat animasi Run/Walk (6-8 frames)", "✓", "Cyclic running animation"],
    ["2.3", "Karakter Design", "Buat animasi Jump (4-6 frames)", "✓", "Jump arc dengan apex"],
    ["2.4", "Karakter Design", "Buat animasi Crouch (2-3 frames)", "✓", "Crouching position"],
    ["2.5", "Karakter Design", "Export sprite sheets sebagai PNG", "✓", "Horizontal strip layout"],
    ["3", "Background Design", "Desain sky layer dengan gradasi", "✓", "Parallax layer terjauh"],
    ["3.1", "Background Design", "Desain mountains/hills layer", "✓", "Middle parallax layer"],
    ["3.2", "Background Design", "Desain trees/vegetation layer", "✓", "Near parallax layer"],
    ["3.3", "Background Design", "Desain foreground decorations", "✓", "Grass, stones di depan"],
    ["4", "Tileset Creation", "Buat ground tiles (center, edges, corners)", "✓", "Modular tileset"],
    ["4.1", "Tileset Creation", "Buat wall tiles (top, middle, bottom)", "✓", "Untuk boundaries"],
    ["4.2", "Tileset Creation", "Buat decorative tiles", "✓", "Visual variety"],
    ["4.3", "Tileset Creation", "Export tileset sebagai spritesheet", "✓", "Grid layout"],
    ["5", "Unity Project Setup", "Buat project baru 2D (URP/Core)", "✓", "Template 2D"],
    ["5.1", "Unity Project Setup", "Setup folder structure", "✓", "Organized assets"],
    ["5.2", "Unity Project Setup", "Import character sprites", "✓", "Set Texture Type: Sprite"],
    ["5.3", "Unity Project Setup", "Slice sprite sheets di Sprite Editor", "✓", "Grid by cell size"],
    ["5.4", "Unity Project Setup", "Import tileset dan slice", "✓", "Sama seperti character"],
    ["5.5", "Unity Project Setup", "Import background images", "✓", "Parallax layers"],
    ["6", "Character Animation", "Buat Animator Controller", "✓", "State machine untuk animations"],
    ["6.1", "Character Animation", "Buat Animation Clips (Idle, Run, Jump, Crouch)", "✓", "Dari sprite frames"],
    ["6.2", "Character Animation", "Setup animation parameters", "✓", "Bool dan Float parameters"],
    ["6.3", "Character Animation", "Buat transitions antar states", "✓", "Dengan conditions"],
    ["6.4", "Character Animation", "Test animations di Play Mode", "✓", "Verify smooth transitions"],
    ["7", "Character Movement", "Buat PlayerMovement.cs script", "✓", "C# script untuk movement"],
    ["7.1", "Character Movement", "Implement horizontal movement", "✓", "GetAxisRaw Horizontal"],
    ["7.2", "Character Movement", "Implement jump mechanics", "✓", "Space key dengan ground check"],
    ["7.3", "Character Movement", "Implement crouch mechanics", "✓", "Ctrl/C key dengan collider resize"],
    ["7.4", "Character Movement", "Setup Rigidbody2D dan BoxCollider2D", "✓", "Physics components"],
    ["7.5", "Character Movement", "Buat GroundCheck object", "✓", "Child transform untuk ground detection"],
    ["7.6", "Character Movement", "Connect script dengan Animator", "✓", "Update parameters dari script"],
    ["8", "Level Design", "Buat Grid dan Tilemap objects", "✓", "Hierarchy: 2D Object > Tilemap"],
    ["8.1", "Level Design", "Setup Tile Palette", "✓", "Window > 2D > Tile Palette"],
    ["8.2", "Level Design", "Drag tiles ke Palette", "✓", "Generate tile assets"],
    ["8.3", "Level Design", "Design level layout dengan Brush tool", "✓", "Tutorial section + challenges"],
    ["8.4", "Level Design", "Add Tilemap Collider 2D", "✓", "Untuk collision detection"],
    ["8.5", "Level Design", "Add Composite Collider 2D", "✓", "Optimize performance"],
    ["8.6", "Level Design", "Setup Ground layer", "✓", "Assign layer ke tilemap"],
    ["9", "Camera System", "Install Cinemachine package", "✓", "Package Manager"],
    ["9.1", "Camera System", "Create 2D Virtual Camera", "✓", "Cinemachine > Create 2D Camera"],
    ["9.2", "Camera System", "Assign Follow target ke Player", "✓", "Drag player ke Follow field"],
    ["9.3", "Camera System", "Configure Framing Transposer", "✓", "Body settings"],
    ["9.4", "Camera System", "Set damping values", "✓", "Smooth camera movement"],
    ["9.5", "Camera System", "Setup Camera Confiner (optional)", "✓", "Polygon collider boundaries"],
    ["9.6", "Camera System", "Test camera follow di Play Mode", "✓", "Verify smooth following"],
    ["10", "Testing & Polish", "Test character movement (WASD + Space + Ctrl)", "✓", "All controls working"],
    ["10.1", "Testing & Polish", "Test all animations play correctly", "✓", "No glitching transitions"],
    ["10.2", "Testing & Polish", "Test camera following smoothly", "✓", "No jittering"],
    ["10.3", "Testing & Polish", "Test collision detection", "✓", "Character doesn't fall through"],
    ["10.4", "Testing & Polish", "Optimize sprite settings", "✓", "Point filtering untuk pixel art"],
    ["10.5", "Testing & Polish", "Add polish (particles, effects)", "✓", "Visual feedback"],
    ["11", "Documentation", "Take screenshots setiap tahap", "✓", "Minimum 8 screenshots"],
    ["11.1", "Documentation", "Write step-by-step explanations", "✓", "Detail untuk setiap screenshot"],
    ["11.2", "Documentation", "Include code snippets", "✓", "PlayerMovement.cs dll"],
    ["11.3", "Documentation", "Create PDF documentation", "✓", "Comprehensive guide"],
    ["12", "Build & Export", "Build game executable", "✓", "File > Build Settings"],
    ["12.1", "Build & Export", "Test build runs correctly", "✓", "Standalone application"],
    ["12.2", "Build & Export", "Delete Library/Temp folders", "✓", "Reduce project size"],
    ["12.3", "Build & Export", "Compress Unity project to RAR", "✓", "Unity_Project.rar"],
    ["12.4", "Build & Export", "Organize submission folder", "✓", "Documentation + Screenshots + Build + RAR"],
]

# Save as CSV
with open('Assignment_Checklist.csv', 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerows(checklist_data)

print("✓ Assignment Checklist created: Assignment_Checklist.csv")
print(f"Total tasks: {len(checklist_data) - 1}")
print(f"Completed tasks: {sum(1 for row in checklist_data[1:] if row[3] == '✓')}")

# Create code snippets file
snippets_content = """
=================================================
UNITY 2D PLATFORMER - CODE SNIPPETS COLLECTION
=================================================

1. PLAYER MOVEMENT SCRIPT (PlayerMovement.cs)
=================================================

using UnityEngine;

public class PlayerMovement : MonoBehaviour
{
    [Header("Movement Settings")]
    public float moveSpeed = 5f;
    public float jumpForce = 10f;
    public float crouchSpeed = 2.5f;
    
    [Header("Ground Check")]
    public Transform groundCheck;
    public float groundCheckRadius = 0.2f;
    public LayerMask groundLayer;
    
    private Rigidbody2D rb;
    private Animator animator;
    private BoxCollider2D boxCollider;
    private bool isGrounded;
    private bool isCrouching;
    private float moveInput;
    private Vector2 originalColliderSize;
    private Vector2 originalColliderOffset;
    
    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
        animator = GetComponent<Animator>();
        boxCollider = GetComponent<BoxCollider2D>();
        
        originalColliderSize = boxCollider.size;
        originalColliderOffset = boxCollider.offset;
    }
    
    void Update()
    {
        isGrounded = Physics2D.OverlapCircle(
            groundCheck.position, 
            groundCheckRadius, 
            groundLayer
        );
        
        moveInput = Input.GetAxisRaw("Horizontal");
        
        if (Input.GetKey(KeyCode.LeftControl) || Input.GetKey(KeyCode.C))
        {
            isCrouching = true;
            HandleCrouch(true);
        }
        else
        {
            isCrouching = false;
            HandleCrouch(false);
        }
        
        if (Input.GetKeyDown(KeyCode.Space) && isGrounded && !isCrouching)
        {
            Jump();
        }
        
        UpdateAnimator();
    }
    
    void FixedUpdate()
    {
        float currentSpeed = isCrouching ? crouchSpeed : moveSpeed;
        rb.velocity = new Vector2(moveInput * currentSpeed, rb.velocity.y);
        
        FlipCharacter();
    }
    
    void Jump()
    {
        rb.velocity = new Vector2(rb.velocity.x, jumpForce);
    }
    
    void HandleCrouch(bool crouch)
    {
        if (crouch)
        {
            boxCollider.size = new Vector2(
                originalColliderSize.x, 
                originalColliderSize.y * 0.5f
            );
            boxCollider.offset = new Vector2(
                originalColliderOffset.x,
                originalColliderOffset.y - (originalColliderSize.y * 0.25f)
            );
        }
        else
        {
            boxCollider.size = originalColliderSize;
            boxCollider.offset = originalColliderOffset;
        }
    }
    
    void FlipCharacter()
    {
        if (moveInput > 0)
        {
            transform.localScale = new Vector3(1, 1, 1);
        }
        else if (moveInput < 0)
        {
            transform.localScale = new Vector3(-1, 1, 1);
        }
    }
    
    void UpdateAnimator()
    {
        animator.SetBool("isRunning", Mathf.Abs(moveInput) > 0);
        animator.SetBool("isGrounded", isGrounded);
        animator.SetBool("isCrouching", isCrouching);
        animator.SetFloat("yVelocity", rb.velocity.y);
    }
    
    void OnDrawGizmosSelected()
    {
        if (groundCheck != null)
        {
            Gizmos.color = Color.red;
            Gizmos.DrawWireSphere(groundCheck.position, groundCheckRadius);
        }
    }
}


2. CAMERA CONTROLLER SCRIPT (CameraController.cs)
=================================================

using UnityEngine;
using Cinemachine;

public class CameraController : MonoBehaviour
{
    [Header("Cinemachine Settings")]
    public CinemachineVirtualCamera virtualCamera;
    public Transform player;
    
    [Header("Camera Bounds")]
    public float minX = -10f;
    public float maxX = 10f;
    public float minY = -5f;
    public float maxY = 5f;
    
    void Start()
    {
        if (virtualCamera != null && player != null)
        {
            virtualCamera.Follow = player;
        }
    }
    
    void LateUpdate()
    {
        Vector3 pos = transform.position;
        pos.x = Mathf.Clamp(pos.x, minX, maxX);
        pos.y = Mathf.Clamp(pos.y, minY, maxY);
        transform.position = pos;
    }
}


3. PARALLAX BACKGROUND SCRIPT (ParallaxBackground.cs)
=================================================

using UnityEngine;

public class ParallaxBackground : MonoBehaviour
{
    [Header("Parallax Settings")]
    public Transform cameraTransform;
    public float parallaxEffectMultiplier = 0.5f;
    
    private Vector3 lastCameraPosition;
    
    void Start()
    {
        if (cameraTransform == null)
        {
            cameraTransform = Camera.main.transform;
        }
        lastCameraPosition = cameraTransform.position;
    }
    
    void LateUpdate()
    {
        Vector3 deltaMovement = cameraTransform.position - lastCameraPosition;
        transform.position += new Vector3(
            deltaMovement.x * parallaxEffectMultiplier, 
            deltaMovement.y * parallaxEffectMultiplier, 
            0
        );
        lastCameraPosition = cameraTransform.position;
    }
}


4. SIMPLE COLLECTIBLE SCRIPT (Collectible.cs)
=================================================

using UnityEngine;

public class Collectible : MonoBehaviour
{
    [Header("Collectible Settings")]
    public int pointValue = 10;
    public AudioClip collectSound;
    
    private void OnTriggerEnter2D(Collider2D other)
    {
        if (other.CompareTag("Player"))
        {
            // Add points to score
            GameManager.Instance.AddScore(pointValue);
            
            // Play sound if assigned
            if (collectSound != null)
            {
                AudioSource.PlayClipAtPoint(collectSound, transform.position);
            }
            
            // Destroy collectible
            Destroy(gameObject);
        }
    }
}


5. GAME MANAGER SCRIPT (GameManager.cs)
=================================================

using UnityEngine;
using UnityEngine.SceneManagement;

public class GameManager : MonoBehaviour
{
    public static GameManager Instance;
    
    [Header("Game Stats")]
    public int currentScore = 0;
    public int playerLives = 3;
    
    void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            DontDestroyOnLoad(gameObject);
        }
        else
        {
            Destroy(gameObject);
        }
    }
    
    public void AddScore(int points)
    {
        currentScore += points;
        Debug.Log("Score: " + currentScore);
    }
    
    public void LoseLife()
    {
        playerLives--;
        if (playerLives <= 0)
        {
            GameOver();
        }
    }
    
    public void GameOver()
    {
        Debug.Log("Game Over! Final Score: " + currentScore);
        // Reload current scene or load game over scene
        SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
    }
    
    public void RestartGame()
    {
        currentScore = 0;
        playerLives = 3;
        SceneManager.LoadScene(0);
    }
}


6. UNITY ANIMATOR PARAMETERS SETUP
=================================================

Animator Parameters yang dibutuhkan:
- isRunning (Bool): true saat karakter bergerak horizontal
- isGrounded (Bool): true saat karakter menyentuh ground
- isCrouching (Bool): true saat tombol crouch ditekan
- yVelocity (Float): velocity vertikal untuk jump/fall detection

Cara setup di Unity:
1. Buka Animator window (Ctrl+9)
2. Klik tab "Parameters"
3. Klik "+" dan pilih tipe parameter
4. Beri nama sesuai list di atas


7. ANIMATOR TRANSITIONS SETUP
=================================================

Idle <-> Run:
- Idle to Run: Condition "isRunning" equals true
- Run to Idle: Condition "isRunning" equals false
- Has Exit Time: unchecked
- Transition Duration: 0.1

Any State -> Jump:
- Condition: "isGrounded" equals false AND "yVelocity" > 0
- Has Exit Time: unchecked
- Transition Duration: 0.25

Jump -> Idle/Run:
- Condition: "isGrounded" equals true
- Has Exit Time: unchecked
- Transition Duration: 0.25

Idle/Run -> Crouch:
- Condition: "isCrouching" equals true
- Has Exit Time: unchecked
- Transition Duration: 0.1

Crouch -> Idle:
- Condition: "isCrouching" equals false
- Has Exit Time: unchecked
- Transition Duration: 0.1


8. UNITY IMPORT SETTINGS FOR SPRITES
=================================================

Texture Type: Sprite (2D and UI)
Sprite Mode: Multiple (untuk sprite sheets)
Pixels Per Unit: 32 (atau sesuai ukuran sprite)
Filter Mode: Point (no filter) - untuk pixel art
Compression: None
Max Size: 2048 atau 4096

Untuk Tileset:
- Sama seperti di atas
- Generate Physics Shape: checked (opsional)


9. CINEMACHINE VIRTUAL CAMERA SETTINGS
=================================================

Follow Target: Player Transform
Look At Target: (kosong untuk 2D)

Body Settings:
- Body: Framing Transposer
- Lookahead Time: 0.2
- Lookahead Smoothing: 10
- Lookahead Ignore Y: checked
- Screen X: 0.5
- Screen Y: 0.5
- Damping X: 1
- Damping Y: 1

Lens Settings:
- Orthographic: checked
- Orthographic Size: 5 (adjust sesuai zoom level)


10. LAYER SETUP FOR 2D PLATFORMER
=================================================

Layers yang diperlukan:
1. Default (0) - untuk general objects
2. Player (8) - untuk player character
3. Ground (9) - untuk platforms dan walls
4. Enemy (10) - untuk enemies
5. Collectible (11) - untuk items

Physics 2D Collision Matrix (Edit > Project Settings > Physics 2D):
- Player collides with: Ground, Enemy
- Enemy collides with: Ground, Player
- Collectible collides with: (nothing, use triggers)
- Ground collides with: Player, Enemy


11. INPUT SETTINGS
=================================================

Default Unity Input (Edit > Project Settings > Input):
- Horizontal: A/D atau Left/Right arrows
- Vertical: W/S atau Up/Down arrows (untuk ladder climbing jika ada)
- Jump: Space
- Fire1: Left Ctrl atau Mouse Left (untuk attack jika ada)

Untuk New Input System (jika menggunakan):
Install via Package Manager > Input System
Buat Input Actions asset dan define:
- Movement (Vector2)
- Jump (Button)
- Crouch (Button)


12. BUILD SETTINGS TIPS
=================================================

Platform: PC, Mac & Linux Standalone (atau sesuai target)
Architecture: x86_64 (64-bit)

Player Settings yang penting:
- Company Name: [Nama Developer]
- Product Name: [Nama Game]
- Default Icon: [Game Icon]
- Resolution: 1920x1080 atau 1280x720 (windowed)
- Fullscreen Mode: Windowed atau Fullscreen Window
- Quality Settings: Medium atau High

Optimization:
- Disable unnecessary quality levels
- Set Vsync: Every V Blank
- Anti Aliasing: Disabled (untuk pixel art)


=================================================
END OF CODE SNIPPETS
=================================================

Note: Semua script di atas dapat langsung digunakan dalam 
Unity project. Pastikan namespace dan component references 
sudah benar sebelum compile.
"""

with open('Code_Snippets.txt', 'w', encoding='utf-8') as f:
    f.write(snippets_content)

print("✓ Code snippets created: Code_Snippets.txt")

# Create asset sources reference
asset_sources = """
=================================================
SUMBER ASSET GRATIS UNTUK GAME 2D PLATFORMER
=================================================

1. TILESET DAN SPRITE COLLECTIONS
=================================================

itch.io Game Assets:
- URL: https://itch.io/game-assets/free/genre-platformer
- Konten: Ribuan tileset gratis, character sprites, animations
- License: Bervariasi (check individual assets)
- Kualitas: Excellent - dari berbagai artist

Kenny.nl:
- URL: https://kenney.nl/assets
- Konten: 1000+ game assets (sprites, UI, audio)
- License: CC0 (Public Domain) - bebas digunakan
- Kualitas: High quality, consistent style

OpenGameArt.org:
- URL: https://opengameart.org/
- Konten: Community-driven, banyak variasi style
- License: Bervariasi (CC-BY, CC0, GPL)
- Kualitas: Varies - check preview

Gameart2d.com Free Assets:
- URL: https://www.gameart2d.com/freebies.html
- Konten: High quality 2D game assets
- License: Free for commercial use
- Kualitas: Professional grade

Craftpix.net Free Assets:
- URL: https://craftpix.net/freebies/
- Konten: 2D game sprites, tilesets, GUI
- License: Free with attribution
- Kualitas: Very high quality


2. CHARACTER SPRITES DAN ANIMATIONS
=================================================

Brackeys First Game Asset Pack:
- URL: https://brackeysgames.itch.io/brackeys-platformer-bundle
- Konten: Complete 2D platformer asset pack
- License: Free untuk personal & commercial
- Include: Character, tiles, background, audio

Pixel Adventure Asset Pack:
- URL: https://pixelfrog-assets.itch.io/pixel-adventure-1
- Konten: Animated characters, enemies, tiles
- License: Free dengan credit
- Style: Vibrant pixel art

Tiny Swords Assets:
- URL: https://pixelfrog-assets.itch.io/tiny-swords
- Konten: Top-down dan side-view sprites
- License: Free dengan credit
- Style: Cute mini characters


3. BACKGROUND DAN ENVIRONMENT
=================================================

Free Parallax Backgrounds:
- URL: https://craftpix.net/freebies/free-parallax-backgrounds/
- Konten: Multi-layer parallax backgrounds
- Themes: Forest, mountain, desert, city, space

Bevouliin Free Game Backgrounds:
- URL: https://free-game-assets.itch.io/
- Konten: High resolution backgrounds
- Format: Layered PNG files

GameDev Market Free Assets:
- URL: https://www.gamedevmarket.net/category/2d/?type=free
- Konten: Various 2D assets termasuk backgrounds
- License: Free tier available


4. AUDIO (MUSIC DAN SOUND EFFECTS)
=================================================

Freesound.org:
- URL: https://freesound.org/
- Konten: Community sound library
- License: CC licenses (vary by file)
- Kualitas: Professional recordings

Incompetech (Kevin MacLeod):
- URL: https://incompetech.com/music/
- Konten: Royalty-free music library
- License: Free dengan attribution
- Genres: Banyak pilihan genre

Purple Planet Music:
- URL: https://www.purple-planet.com/
- Konten: Free background music
- License: Attribution required
- Quality: Professionally produced

Zapsplat:
- URL: https://www.zapsplat.com/
- Konten: Sound effects library
- License: Free dengan attribution
- Categories: Comprehensive SFX collection

Mixkit:
- URL: https://mixkit.co/free-sound-effects/game/
- Konten: Game sound effects
- License: Free untuk commercial use
- Quality: High quality modern SFX


5. UI ELEMENTS DAN GUI
=================================================

Kenney UI Pack:
- URL: https://kenney.nl/assets/ui-pack
- Konten: Complete UI elements
- License: CC0 (Public Domain)
- Include: Buttons, panels, icons

Itch.io UI Collections:
- URL: https://itch.io/game-assets/tag-ui
- Konten: Various UI packs
- Styles: Pixel art, modern, fantasy

Game-icons.net:
- URL: https://game-icons.net/
- Konten: 4000+ game icons
- License: CC-BY 3.0
- Format: SVG, PNG


6. FONTS UNTUK GAME
=================================================

Google Fonts:
- URL: https://fonts.google.com/
- License: Open source
- Recommended untuk UI: Press Start 2P, VT323, Bungee

DaFont:
- URL: https://www.dafont.com/
- Categories: Berbagai style font
- License: Check individual fonts
- Popular: Pixel fonts, retro game fonts

FontStruct:
- URL: https://fontstruct.com/
- Konten: User-created fonts
- Great for: Pixel dan retro style


7. PARTICLE EFFECTS
=================================================

Unity Particle Pack (Asset Store):
- Free dari Unity Technologies
- Include: Various particle systems
- Konten: Explosions, magic, smoke, etc.

Brackeys Particle Effects:
- Available di Unity forum
- Simple 2D particle sprites
- Easy to implement


8. TOOLS UNTUK MEMBUAT ASSET SENDIRI
=================================================

Sprite Creation:
- Piskel: https://www.piskelapp.com/ (Free, web & desktop)
- Aseprite: https://www.aseprite.org/ (Paid, $20)
- GIMP: https://www.gimp.org/ (Free, open source)
- Krita: https://krita.org/ (Free, open source)

Tilemap Creation:
- Tiled Map Editor: https://www.mapeditor.org/ (Free)
- PyxelEdit: https://pyxeledit.com/ (Paid)

Animation:
- DragonBones: http://dragonbones.com/ (Free)
- Spine: http://esotericsoftware.com/ (Paid)

Audio Creation:
- LMMS: https://lmms.io/ (Free DAW)
- Audacity: https://www.audacityteam.org/ (Free audio editor)
- Bfxr: https://www.bfxr.net/ (Free SFX generator)
- ChipTone: https://sfbgames.itch.io/chiptone (Free retro SFX)


9. CARA MENGGUNAKAN ASSET DARI STORE (50% RULE)
=================================================

Sesuai ketentuan tugas, maksimal 50% asset dari store:

Strategi Kombinasi:
1. Buat karakter sendiri (100% original) ✓
2. Gunakan tileset dari store, tapi modifikasi warna/details (50% original)
3. Buat 2-3 animation frames sendiri, gunakan reference dari store
4. Background: layer composition sendiri dari multiple sources
5. Audio: kombinasi free assets dengan editing sendiri

Tips Legal:
- Selalu baca license agreement asset
- Berikan credit jika diminta
- Simpan screenshot license terms untuk dokumentasi
- Untuk commercial use, pastikan license allow


10. QUALITY CHECKLIST UNTUK ASSET
=================================================

Sebelum menggunakan asset, check:

Visual Assets:
□ Resolution cukup tinggi (minimal 512px untuk sprites)
□ Style konsisten dengan asset lain
□ Format file supported (PNG dengan transparency)
□ License jelas dan legal

Audio Assets:
□ Sample rate minimal 44.1kHz
□ Format: WAV atau OGG (hindari MP3 untuk game)
□ Volume levels konsisten
□ No clipping atau distortion

Tileset:
□ Tile edges seamless (bisa connect tanpa visible seams)
□ Power of 2 dimensions (16x16, 32x32, 64x64)
□ Consistent pixel density
□ Complete set (corners, edges, centers)


=================================================
TIPS AKHIR
=================================================

1. Bookmark semua resource links untuk future projects
2. Organize downloaded assets dalam folder structure yang baik
3. Keep license.txt file dalam project untuk reference
4. Mix dan match assets dari different sources carefully
5. Modify store assets untuk make them unique
6. Credit artists jika diminta oleh license
7. Build personal asset library over time

Untuk tugas ini, focus pada:
- 100% original character sprites (Piskel)
- Mix of free tilesets (modified untuk uniqueness)
- Free audio assets (dengan proper attribution)
- Total originality > 50% untuk pass requirement

=================================================
END OF ASSET SOURCES REFERENCE
=================================================
"""

with open('Asset_Sources_Reference.txt', 'w', encoding='utf-8') as f:
    f.write(asset_sources)

print("✓ Asset sources reference created: Asset_Sources_Reference.txt")
print("\n" + "="*50)
print("ALL SUPPLEMENTARY FILES CREATED SUCCESSFULLY!")
print("="*50)
print("\nFiles created:")
print("1. Assignment_Checklist.csv - Task completion tracker")
print("2. Code_Snippets.txt - All C# scripts dan setup guides")
print("3. Asset_Sources_Reference.txt - Comprehensive resource list")
