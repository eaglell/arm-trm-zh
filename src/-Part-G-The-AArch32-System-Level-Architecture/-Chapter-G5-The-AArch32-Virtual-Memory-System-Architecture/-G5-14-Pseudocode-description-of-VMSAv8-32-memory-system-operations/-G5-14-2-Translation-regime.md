##### ​G5.14.2 Translation regime

##### G5.14.2 Translation regime

The architecture specifies translation regimes in terms of Privilege Level (PL). An alternative approach is used in pseudocode where regimes are expressed in terms of Exception Levels instead, mirroring regimes in AArch64. The pseudocode and ARM use a differently named but equivalent set of regimes:

<div>

| Pseudocode Regime | Equivalent ARM regime                                |
|-------------------|------------------------------------------------------|
| Regime_EL10       | Secure PL1&0 when EL3 is AArch64 or Non-Secure PL1&0 |
| Regime_EL30       | Secure PL1&0 when EL3 is AArch32                     |
| Regime_EL2        | Non-Secure PL2                                       |

Table G5-36 Pseudocode and equivalent ARM regimes

</div>
