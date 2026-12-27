using UnityEngine;

/// <summary>
/// Free MIT jump-feel module for Unity 2D (Rigidbody2D).
/// Describe the jump you want (height + time to apex); gravity and launch speed are derived.
/// Adds coyote time, jump buffering and a variable jump cut.
/// Uses the legacy Input Manager button "Jump". On Unity 6, Rigidbody2D.velocity is linearVelocity.
/// </summary>
[RequireComponent(typeof(Rigidbody2D))]
public class CoyoteBufferJump : MonoBehaviour
{
    public float jumpHeight = 3f;
    public float timeToApex = 0.4f;
    public float coyoteTime = 0.1f;
    public float jumpBuffer = 0.12f;
    public float jumpCut = 0.5f;
    public Transform groundCheck;
    public LayerMask groundMask;

    Rigidbody2D rb;
    float jumpVelocity, coyote, buffer;

    Vector2 Vel
    {
        get
        {
#if UNITY_6000_0_OR_NEWER
            return rb.linearVelocity;
#else
            return rb.velocity;
#endif
        }
        set
        {
#if UNITY_6000_0_OR_NEWER
            rb.linearVelocity = value;
#else
            rb.velocity = value;
#endif
        }
    }

    void Awake()
    {
        rb = GetComponent<Rigidbody2D>();
        float g = 2f * jumpHeight / (timeToApex * timeToApex);
        rb.gravityScale = g / Mathf.Abs(Physics2D.gravity.y);
        jumpVelocity = 2f * jumpHeight / timeToApex;
    }

    void Update()
    {
        if (Input.GetButtonDown("Jump")) buffer = jumpBuffer; else buffer -= Time.deltaTime;
        if (Input.GetButtonUp("Jump") && Vel.y > 0f)
            Vel = new Vector2(Vel.x, Vel.y * jumpCut);
    }

    void FixedUpdate()
    {
        bool grounded = Physics2D.OverlapCircle(groundCheck.position, 0.1f, groundMask);
        coyote = grounded ? coyoteTime : coyote - Time.fixedDeltaTime;
        if (buffer > 0f && coyote > 0f)
        {
            Vel = new Vector2(Vel.x, jumpVelocity);
            buffer = 0f;
            coyote = 0f;
        }
    }
}
