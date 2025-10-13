#include "MyPlayerController.h"

void AMyPlayerController::MoveForward(float Value)
{
	// Add movement logic here
	// Example: Get the controlled pawn and apply movement
	if (Value != 0.0f)
	{
		APawn* const Pawn = GetPawn();
		if (Pawn)
		{
			Pawn->AddMovementInput(Pawn->GetActorForwardVector(), Value);
		}
	}
}

void AMyPlayerController::Turn(float Value)
{
	// Add turning logic here
	if (Value != 0.0f)
	{
		// AddYawInput applies the value to the controller's yaw
		AddYawInput(Value);
	}
}

void AMyPlayerController::LookUp(float Value)
{
	// Add look up/down logic here
	if (Value != 0.0f)
	{
		// AddPitchInput applies the value to the controller's pitch
		AddPitchInput(Value);
	}
}

void AMyPlayerController::SetupInputComponent()
{
	// Call the parent class's SetupInputComponent
	Super::SetupInputComponent();

	// Bind the input axis to the corresponding functions
	InputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);
	InputComponent->BindAxis("Turn", this, &AMyPlayerController::Turn);
	InputComponent->BindAxis("LookUp", this, &AMyPlayerController::LookUp);
}