#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "MyPlayerController.generated.h"

/**
 * 
 */
UCLASS()
class MYGAME_API AMyPlayerController : public APlayerController
{
	GENERATED_BODY()

public:
	// Handles the input for moving forward/backward
	void MoveForward(float Value);

	// Handles the input for turning left/right
	void Turn(float Value);

	// Handles the input for looking up/down
	void LookUp(float Value);

protected:
	// Called when the game starts or when spawned
	virtual void SetupInputComponent() override;
};