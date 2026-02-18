# Simple vacuum cleaner agent
import random
def vacuum_agent():
    # Get initial state
    a = random.choice(['c','d'])
    b = random.choice(['c','d'])

    # print("Enter room states (c for clean, d for dirty):")
    # a = input("Room A: ").lower()
    # b = input("Room B: ").lower()
    
    # Convert to 1=dirty, 0=clean
    dirty_a = 1 if a == 'd' else 0
    dirty_b = 1 if b == 'd' else 0
    
    location = 'A'  # Start in room A
    steps = 0
    
    print("\n" + "=" * 30)
    print("STARTING CLEANING")
    print("=" * 30)
    
    while dirty_a == 1 or dirty_b == 1:
        steps += 1
        print(f"\nStep {steps}:")
        print(f"Location: Room {location}")
        
        if location == 'A':
            if dirty_a == 1:
                print("Action: SUCK (cleaning Room A)")
                dirty_a = 0
            else:
                print("Room A already clean, moving to Room B")
                location = 'B'
        else:  # location == 'B'
            if dirty_b == 1:
                print("Action: SUCK (cleaning Room B)")
                dirty_b = 0
            else:
                print("Room B already clean, moving to Room A")
                location = 'A'
        
        # Show current status
        print(f"Status: A={'Dirty' if dirty_a else 'Clean'}, B={'Dirty' if dirty_b else 'Clean'}")
    
    print("\n" + "=" * 30)
    print(f"✓ DONE! Both rooms clean in {steps} steps")
    print("=" * 30)

# Run the agent
vacuum_agent()