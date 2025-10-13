// MyPlayerController.cpp
#include "MyPlayerController.h"
#include "Engine/World.h"

AMyPlayerController::AMyPlayerController()
{
	bShowMouseCursor = true;
	DefaultMouseCursor = EMouseCursor::Crosshairs;
}

void AMyPlayerController::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Bind axis mappings
	check(InputComponent);
	InputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);
	InputComponent->BindAxis("MoveRight", this, &AMyPlayerController::MoveRight);

	// Bind action mappings
	InputComponent->BindAction("Jump", IE_Pressed, this, &AMyPlayerController::Jump);
	InputComponent->BindAction("Shoot", IE_Pressed, this, &AMyPlayerController::Shoot);
}

void AMyPlayerController::MoveForward(float Value)
{
	// Logic for moving the pawn forward/backward
	if (Value != 0.0f)
	{
		APawn* ControlledPawn = GetPawn();
		if (ControlledPawn != nullptr)
		{
			ControlledPawn->AddMovementInput(GetPawn()->GetActorForwardVector(), Value);
		}
	}
}

void AMyPlayerController::MoveRight(float Value)
{
	// Logic for moving the pawn right/left
	if (Value != 0.0f)
	{
		APawn* ControlledPawn = GetPawn();
		if (ControlledPawn != nullptr)
		{
			ControlledPawn->AddMovementInput(GetPawn()->GetActorRightVector(), Value);
		}
	}
}

void AMyPlayerController::Jump()
{
	// Logic for making the pawn jump
	APawn* ControlledPawn = GetPawn();
	if (ControlledPawn != nullptr)
	{
		ControlledPawn->Jump();
	}
}

void AMyPlayerController::Shoot()
{
	// Logic for shooting a weapon
	// e.g., spawn a projectile, play an animation, apply damage
	// This is a placeholder for more complex logic
	GEngine->AddOnScreenDebugMessage(-1, 2.0f, FColor::Red, TEXT("Shoot button pressed!"));
}