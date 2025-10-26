
# Create C# script examples for Unity 2D platformer

# 1. Player Movement Script
player_movement_script = """using UnityEngine;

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
    private bool isGrounded;
    private bool isCrouching;
    private float moveInput;
    
    void Start()
    {
        rb = GetComponent<Rigidbody2D>();
        animator = GetComponent<Animator>();
    }
    
    void Update()
    {
        // Ground Check
        isGrounded = Physics2D.OverlapCircle(groundCheck.position, groundCheckRadius, groundLayer);
        
        // Movement Input
        moveInput = Input.GetAxisRaw("Horizontal");
        
        // Crouch Input
        if (Input.GetKey(KeyCode.LeftControl) || Input.GetKey(KeyCode.C))
        {
            isCrouching = true;
        }
        else
        {
            isCrouching = false;
        }
        
        // Jump Input
        if (Input.GetKeyDown(KeyCode.Space) && isGrounded)
        {
            rb.velocity = new Vector2(rb.velocity.x, jumpForce);
        }
        
        // Update Animator
        UpdateAnimator();
    }
    
    void FixedUpdate()
    {
        // Apply Movement
        float currentSpeed = isCrouching ? crouchSpeed : moveSpeed;
        rb.velocity = new Vector2(moveInput * currentSpeed, rb.velocity.y);
        
        // Flip Character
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
}"""

# 2. Camera Controller Script
camera_controller_script = """using UnityEngine;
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
        // Clamp camera position within bounds
        Vector3 pos = transform.position;
        pos.x = Mathf.Clamp(pos.x, minX, maxX);
        pos.y = Mathf.Clamp(pos.y, minY, maxY);
        transform.position = pos;
    }
}"""

print("C# Scripts created successfully!")
print("\n=== PLAYER MOVEMENT SCRIPT ===")
print(player_movement_script)
print("\n=== CAMERA CONTROLLER SCRIPT ===")
print(camera_controller_script)
