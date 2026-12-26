##### ​B2.3.9 Definition of an Architecturally
Allowed Execution

##### B2.3.9 Definition of an Architecturally Allowed Execution

An Architecturally Allowed Execution must satisfy the *External visibility requirement*, which is formulated in terms of an ordering relation called *Ordered-before*. An execution that does not satisfy the external visibility requirement is an Architecturally Forbidden Execution.

<span id="chdgejgh">Ordered-before</span>  
An Effect E<sub>1</sub> is *Ordered-before* an Effect E<sub>2</sub> if one of the following applies:

- E<sub>1</sub> is Hardware-required-ordered-before E<sub>2</sub>.

- E<sub>1</sub> is Observed-by E<sub>2</sub>.

- All of the following apply:

  - E<sub>1</sub> is Ordered-before E<sub>3</sub>.

  - E<sub>3</sub> is Ordered-before E<sub>2</sub>.

<span id="chdbcfgj">External visibility requirement</span>  
The External visibility requirement is defined as follows: an Architecturally Allowed Execution must not exhibit a cycle in the Ordered-before relation.

In particular, for an Effect E<sub>1</sub> that is Ordered-before an Effect E<sub>2</sub>, the External visibility requirement requires that E<sub>2</sub> is not Observed-by E<sub>1</sub>.
