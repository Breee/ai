package reconcile

// Desired returns the desired replica count without modifying the input.
func Desired(current, target int) int { return current + target }
