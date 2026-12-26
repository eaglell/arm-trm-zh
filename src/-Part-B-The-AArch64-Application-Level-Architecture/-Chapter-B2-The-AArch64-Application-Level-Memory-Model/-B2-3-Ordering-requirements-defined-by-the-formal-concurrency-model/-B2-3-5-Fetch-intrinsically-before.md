##### ​B2.3.5 Fetch-intrinsically-before

##### B2.3.5 Fetch-intrinsically-before

An Effect E<sub>1</sub> is *Fetch-intrinsically-before* an Effect E<sub>2</sub> if all of the following apply:

- E<sub>1</sub> is an Implicit Instruction Memory Read Effect.

- There is an Intrinsic Data Dependency from E<sub>1</sub> to E<sub>3</sub>.

- E<sub>3</sub> is a Branching Effect.

- One of the following applies:

  - There is an Intrinsic Control Dependency from E<sub>3</sub> to E<sub>2</sub>.

  - All of the following apply:

    - There is an Intrinsic Control Dependency from E<sub>3</sub> to E<sub>4</sub>.

    - There is an Intrinsic Data Dependency from E<sub>4</sub> to E<sub>2</sub>.
