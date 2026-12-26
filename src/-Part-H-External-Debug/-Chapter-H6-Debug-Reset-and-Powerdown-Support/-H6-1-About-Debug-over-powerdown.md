#### ​H6.1 About Debug over powerdown

#### H6.1 About Debug over powerdown

Arm A-profile external debug defines a logical model for the hardware on which a PE executes. This hardware is logically split into the *Core power domain* and the *Debug power domain*, and the model contains descriptions of the states of those domains. See:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-2-Power-domains-and-debug?lang=en#chdgdhjg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-2-Power-domains-and-debug?lang=en#chdgdhjg">Power domains and debug</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-3-Core-power-domain-power-states?lang=en#chdjjjee">Core power domain power states</a>.

An implementation may allow power domains to be powered up and down independently. Debug over powerdown provides:

- A facility for software executing on the PE to save and restore the PE state on behalf of a self-hosted or external debugger or both. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-6-Debug-OS-Save-and-Restore-sequences?lang=en#chdfiadg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-6-Debug-OS-Save-and-Restore-sequences?lang=en#chdfiadg">Debug OS Save and Restore sequences</a>.

- A facility for an external debugger to request power up of the Core power domain. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-4-Powerup-request-mechanism?lang=en#babbbiih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-4-Powerup-request-mechanism?lang=en#babbbiih">Powerup request mechanism</a>.

- A facility for an external debugger, or software executing on the PE, to request emulation of powerdown of the Core power domain. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-5-Emulating-low-power-states?lang=en#chddfhhh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-5-Emulating-low-power-states?lang=en#chddfhhh">Emulating low-power states</a>.
