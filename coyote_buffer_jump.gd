extends CharacterBody2D
## Free MIT jump-feel module for Godot 4.x (CharacterBody2D).
## Describe the jump you want (height + time to apex); gravity and launch speed are derived.
## Adds coyote time, jump buffering and a variable jump cut.
## Required Input Map actions: "jump", "move_left", "move_right".

@export var jump_height := 96.0
@export var time_to_apex := 0.40
@export var coyote_time := 0.10
@export var jump_buffer := 0.12
@export var jump_cut := 0.5
@export var run_speed := 220.0

var gravity := 0.0
var jump_velocity := 0.0
var _coyote := 0.0
var _buffer := 0.0


func _ready() -> void:
	gravity = 2.0 * jump_height / (time_to_apex * time_to_apex)
	jump_velocity = -2.0 * jump_height / time_to_apex


func _physics_process(delta: float) -> void:
	if is_on_floor():
		_coyote = coyote_time
	else:
		_coyote = max(_coyote - delta, 0.0)
		velocity.y += gravity * delta

	if Input.is_action_just_pressed("jump"):
		_buffer = jump_buffer
	else:
		_buffer = max(_buffer - delta, 0.0)

	if _buffer > 0.0 and _coyote > 0.0:
		velocity.y = jump_velocity
		_buffer = 0.0
		_coyote = 0.0

	if Input.is_action_just_released("jump") and velocity.y < 0.0:
		velocity.y *= jump_cut

	velocity.x = Input.get_axis("move_left", "move_right") * run_speed
	move_and_slide()
