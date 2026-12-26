##### ​B2.3.4
Translation-intrinsically-before

##### B2.3.4 Translation-intrinsically-before

Intrinsic Direct Data Dependency  
There is an *Intrinsic Direct Data Dependency* from an Effect E<sub>1</sub> to an Effect E<sub>2</sub> if all of the following apply:

- There is an Intrinsic Data Dependency from E<sub>1</sub> to E<sub>2</sub>.

- It is not the case that all of the following apply:

  - There is an Intrinsic Data Dependency from E<sub>1</sub> to E<sub>3</sub>.

  - E<sub>3</sub> is a Memory Effect.

  - There is an Intrinsic Data Dependency from E<sub>3</sub> to E<sub>2</sub>.

Translation-intrinsically-before  
An Effect E<sub>1</sub> is *Translation-intrinsically-before* an Effect E<sub>2</sub> if all of the following apply:

- E<sub>1</sub> is an Implicit TTD Memory Read Effect.

- There is an Intrinsic Direct Data Dependency from E<sub>1</sub> to E<sub>3</sub>.

- E<sub>3</sub> is a Branching Effect.

- There is an Intrinsic Control Dependency from E<sub>3</sub> to E<sub>2</sub>.

- One of the following applies:

  - E<sub>2</sub> is an Explicit Memory Effect.

  - E<sub>2</sub> is an Implicit Tag Memory Read Effect.

  - E<sub>2</sub> is an MMU Fault Effect.

  - E<sub>2</sub> is a TagCheck Fault Effect.
