##### ​B2.3.3
Tag-check-intrinsically-before

##### B2.3.3 Tag-check-intrinsically-before

Tag-check-before  
An Effect E<sub>1</sub> is *Tag-check-before* an Effect E<sub>2</sub> if all of the following apply:

- E<sub>1</sub> is an Implicit Tag Memory Read Effect.

- There is an Intrinsic Data Dependency from E<sub>1</sub> to E<sub>3</sub>.

- E<sub>3</sub> is a Branching Effect.

- There is an Intrinsic Control Dependency from E<sub>3</sub> to E<sub>2</sub>.

- One of the following applies:

  - E<sub>2</sub> is an Explicit Memory Effect.

  - E<sub>2</sub> is a TagCheck Fault Effect.

Tag-check-intrinsically-before  
An Effect E<sub>1</sub> is *Tag-check-intrinsically-before* an Effect E<sub>2</sub> if all of the following apply:

- E<sub>1</sub> is Tag-check-before E<sub>2</sub>.

- It is not the case that E<sub>2</sub> is an Explicit Memory Read Effect.
