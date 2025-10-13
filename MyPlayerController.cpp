// Fill out your copyright notice in the Description page of Project Settings.

#include "MyPlayerController.h"

AMyPlayerController::AMyPlayerController()
{
	// Enable ticking
	PrimaryActorTick.bCanEverTick = true;
}

void AMyPlayerController::SetupInputComponent()
{
	Super::SetupInputComponent();

	// Bind input axis
	if (InputComponent)
	{
		InputComponent->BindAxis("MoveForward", this, &AMyPlayerController::MoveForward);
		InputComponent->BindAxis("MoveRight", this, &AMyPlayerController::MoveRight);
		InputComponent->BindAction("Jump", IE_Pressed, this, &AMyPlayerController::Jump);
		InputComponent->BindAction("Jump", IE_Released, this, &AMyPlayerController::StopJump);
	}
}

void AMyPlayerController::MoveForward(float Value)
{
	// Handle forward/backward movement input
	if (Value != 0.0f)
	{
		// Add movement input in the direction the player is facing
		AddMovementInput(GetPawn()->GetActorForwardVector(), Value);
	}
}

void AMyPlayerController::MoveRight(float Value)
{
	// Handle right/left movement input
	if (Value != 0.0f)
	{
		// Add movement input in the direction the player is facing, perpendicular to forward
		AddMovementInput(GetPawn()->GetActorRightVector(), Value);
	}
}

void AMyPlayerController::Jump()
{
	// Handle jump input start
	if (GetPawn() != nullptr)
	{
		GetPawn()->Jump();
	}
}

void AMyPlayerController::StopJump()
{
	// Handle jump input end
	if (GetPawn() != nullptr)
	{
		GetPawn()->StopJumping();
	}
}