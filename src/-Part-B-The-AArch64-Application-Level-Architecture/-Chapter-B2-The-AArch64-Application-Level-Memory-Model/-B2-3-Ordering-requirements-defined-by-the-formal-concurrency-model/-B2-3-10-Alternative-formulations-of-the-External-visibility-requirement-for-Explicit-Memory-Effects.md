##### ​B2.3.10 Alternative formulations of the
External visibility requirement for Explicit Memory Effects

##### B2.3.10 Alternative formulations of the External visibility requirement for Explicit Memory Effects

###### B2.3.10.1 Additional ordering relations

Single-copy-atomic-ordered-before  
A Memory Read Effect E<sub>1</sub> is *single-copy-atomic-ordered-before* another Memory Read Effect E<sub>2</sub> if all the following apply:

- E<sub>1</sub> belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

- E<sub>1</sub> Reads-from-memory a Memory Write Effect E<sub>3</sub>.

- E<sub>1</sub> and E<sub>3</sub> are from different Processing Elements.

- E<sub>2</sub> Reads-from-memory a Memory Write Effect E<sub>4</sub>.

- E<sub>2</sub> and E<sub>4</sub> are from the same Processing Element.

###### B2.3.10.2 External completion requirement for Explicit Memory Effects

The *External completion requirement for Explicit Memory Effects* is an alternative way of formulating the External visibility requirement, in the context of Explicit Memory Effects only.

The Completes-before order is a total order that corresponds to the order in which Memory Effects complete within the system. Effects E<sub>1</sub> and E<sub>2</sub> constitute a single entry in the Completes-before order, if any of the following applies:

- All of the following apply:

  - E<sub>1</sub> is a Memory Write Effect.

  - E<sub>2</sub> is a Memory Write Effect.

  - E<sub>1</sub> belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

- All of the following apply:

  - E<sub>1</sub> is a Memory Read Effect.

  - E<sub>2</sub> is a Memory Read Effect.

  - E<sub>1</sub> belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

  - E<sub>1</sub> Reads-from-memory a Memory Write Effect E<sub>3</sub>.

  - E<sub>1</sub> and E<sub>3</sub> are from different Processing Elements.

  - E<sub>2</sub> Reads-from-memory a Memory Write Effect E<sub>4</sub>.

  - E<sub>2</sub> and E<sub>4</sub> are from different Processing Elements.

- All of the following apply:

  - E<sub>1</sub> is a Memory Read Effect.

  - E<sub>2</sub> is a Memory Read Effect.

  - E<sub>1</sub> belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

  - E<sub>1</sub> Reads-from-memory a Memory Write Effect E<sub>3</sub>.

  - E<sub>1</sub> and E<sub>3</sub> are from the same Processing Element.

  - E<sub>2</sub> Reads-from-memory a Memory Write Effect E<sub>4</sub>.

  - E<sub>2</sub> and E<sub>4</sub> are from the same Processing Element.

  - E<sub>3</sub> belongs to the same single-copy-atomic grouping as E<sub>4</sub>.

All other Memory Read Effects constitute distinct entries in the Completes-before order.

Completes-before  
A Memory Read or Write Effect E<sub>1</sub> completes-before a Memory Read or Write Effect E<sub>2</sub> if E<sub>1</sub> appears in the *Completes-before* order before E<sub>2</sub>.

Deriving Reads-from-memory and Coherence order from the Completes-before order  
The Reads-from-memory relation can be derived from the Completes-before order by specifying which Memory Write Effect every Memory Read Effect gets its value from. Specifically, for a Memory Read Effect E<sub>1</sub> one of the following must apply:

- If all of the following apply:

  - There is a Memory Write Effect E<sub>2</sub>.

  - E<sub>1</sub> is a Local memory read successor of E<sub>2</sub>.

  - E<sub>1</sub> Completes-before E<sub>2</sub>.

  - There is no Memory Write Effect E<sub>3</sub> to the Same Location in the Completes-before order between E<sub>2</sub> and an Explicit Memory Read Effect E<sub>4</sub> to the Same Location that appears in program order before E<sub>1</sub>.

  then it must be that E<sub>1</sub> Reads-from-memory E<sub>2</sub>.

- If all of the following apply:

  - There is a Memory Write Effect E<sub>2</sub> (possibly representing the writing of the initial value to the Location).

  - E<sub>2</sub> and E<sub>1</sub> are to the Same Location.

  - E<sub>2</sub> Completes-before E<sub>1</sub>.

  - It is not the case that E<sub>2</sub> Completes-before a Memory Write Effect E<sub>3</sub> and E<sub>1</sub> is the Local memory read successor of E<sub>3</sub>.

  - There is no Memory Write Effect E<sub>4</sub> to the Same Location in the Completes-before order between E<sub>2</sub> and E<sub>1</sub>.

  - There is no Memory Write Effect E<sub>5</sub> to the Same Location in the Completes-before order between E<sub>2</sub> and a Memory Read Effect E<sub>6</sub> to the Same Location that appears in program order before E<sub>1</sub>.

  then it must be that E<sub>1</sub> Reads-from-memory E<sub>2</sub>.

The Coherence order can be derived from the Completes-before order by letting the Coherence order of Memory Write Effects to a memory location be the order in which those Memory Write Effects appear in the Completes-before order. The final value of each memory location is therefore determined by the final Memory Write Effect to each Location in the Completes-before order. If no such Memory Write Effect exists for a given Location, the final value is the initial value of that Location.

External completion requirement for Explicit Memory Effects  
The External completion requirement for Explicit Memory Effects requires that an Memory Effect E<sub>1</sub> Completes-before a Memory Effect E<sub>2</sub> if any of the following statements are true:

- E<sub>1</sub> is Locally-hardware-required-ordered-before E<sub>2</sub>.

- E<sub>1</sub> is a Memory Read Effect, E<sub>2</sub> is a Memory Read Effect, and E<sub>1</sub> is single-copy-atomic-ordered-before E<sub>2</sub>.

###### B2.3.10.3 External global completion requirement for Explicit Memory Effects

The *External global completion requirement for Explicit Memory Effects* is an alternative way of formulating the External visibility requirement, in the context of Explicit Memory Effects only.

The Globally-completes-before order is a total order that corresponds to the order in which Memory Effects complete within the system. Effects E<sub>1</sub> and E<sub>2</sub> constitute a single entry in the Globally-completes-before order, if any of the following applies:

- All of the following apply:

  - E<sub>1</sub> is a Memory Write Effect.

  - E<sub>2</sub> is a Memory Write Effect.

  - E<sub>1</sub> belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

- All of the following apply:

  - E<sub>1</sub> is a Memory Read Effect.

  - E<sub>2</sub> is a Memory Read Effect.

  - E<sub>1</sub> belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

  - E<sub>1</sub> Reads-from-memory a Memory Write Effect E<sub>3</sub>.

  - E<sub>1</sub> and E<sub>3</sub> are from different Processing Elements.

  - E<sub>2</sub> Reads-from-memory a Memory Write Effect E<sub>4</sub>.

  - E<sub>2</sub> and E<sub>4</sub> are from different Processing Elements.

- All of the following apply:

  - E<sub>1</sub> is a Memory Read Effect.

  - E<sub>2</sub> is a Memory Read Effect.

  - E<sub>1</sub> belongs to the same single-copy-atomic grouping as E<sub>2</sub>.

  - E<sub>1</sub> Reads-from-memory a Memory Write Effect E<sub>3</sub>.

  - E<sub>1</sub> and E<sub>3</sub> are from the same Processing Element.

  - E<sub>2</sub> Reads-from-memory a Memory Write Effect E<sub>4</sub>.

  - E<sub>2</sub> and E<sub>4</sub> are from the same Processing Element.

  - E<sub>3</sub> belongs to the same single-copy-atomic grouping as E<sub>4</sub>.

All other Memory Read Effects constitute distinct entries in the Globally-completes-before order.

Globally-completes-before  
A Memory Read or Write Effect E<sub>1</sub> *Globally-completes-before* a Memory Read or Write Effect E<sub>2</sub> if E<sub>1</sub> appears in the Globally-completes-before order before E<sub>2</sub>.

Deriving Reads-from-memory and Coherence order from the Globally-completes-before order  
The Reads-from-memory relation can be derived from the Globally-completes-before order by specifying which Memory Write Effect every Memory Read Effect gets its value from. Specifically, for a Memory Read Effect E<sub>1</sub> it must be that if all of the following applies:

- There is Memory Write Effect E<sub>2</sub> (possibly representing the writing of the initial value to the Location).

- E<sub>2</sub> Globally-completes-before E<sub>1</sub>.

- E<sub>1</sub> and E<sub>2</sub> are to the Same Location.

- There is no Memory Write Effect E<sub>3</sub> to the Same Location in the Globally-completes-before order between E<sub>2</sub> and E<sub>1</sub>.

- There is no Memory Write Effect E<sub>4</sub> to the Same Location in the Globally-completes-before order between E<sub>2</sub> and an Explicit Memory Read Effect E<sub>5</sub> to the Same Location that appears in program order before E<sub>1</sub>.

then it must be that E<sub>1</sub> Reads-from-memory E<sub>2</sub>.

The Coherence order can be derived from the Globally-completes-before order by letting the Coherence order of Memory Write Effects to a memory location be the order in which those Memory Write Effects appear in the Globally-completes-before order. The final value of each memory location is therefore determined by the final Memory Write Effect to each Location in the Globally-completes-before order. If no such Memory Write Effect exists for a given Location, the final value is the initial value of that Location.

External global completion requirement  
The External global completion requirement requires that a Memory Effect E<sub>1</sub> Globally-completes-before a Memory Effect E<sub>2</sub> if any of the following statements are true:

- E<sub>1</sub> is Locally-hardware-required-ordered-before E<sub>2</sub> and one of the following applies:

  - E<sub>1</sub> is a Memory Write Effect.

  - E<sub>1</sub> is a Memory Read Effect, and one of the following applies:

    - E<sub>1</sub> Reads-from-memory a Memory Write Effect E<sub>3</sub>, and E<sub>1</sub> and E<sub>3</sub> are from different Processing Elements, or.

    - E<sub>1</sub> Reads-from-memory a Memory Write Effect E<sub>3</sub>, E<sub>1</sub>, and E<sub>3</sub> are from the same Processing Element, and E<sub>3</sub> is Locally-hardware-required-ordered-before E<sub>2</sub>.

- E<sub>1</sub> is a Memory Read Effect, E<sub>2</sub> is a Memory Read Effect, and E<sub>1</sub> is single-copy-atomic-ordered before E<sub>2</sub>.
