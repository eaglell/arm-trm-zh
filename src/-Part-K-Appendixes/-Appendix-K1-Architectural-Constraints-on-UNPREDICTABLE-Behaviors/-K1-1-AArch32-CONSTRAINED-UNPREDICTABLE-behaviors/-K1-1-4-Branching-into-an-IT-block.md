##### ​K1.1.4 Branching into an IT block

##### K1.1.4 Branching into an IT block

Branching into an IT block leads to <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior. Execution starts from the address determined by the branch, but each instruction in the IT block is:

- Executed as if it were not in an IT block. This means that it is executed unconditionally.

- Executed as if it had passed its <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babidaeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babidaeb">Condition code check</a> within an IT block.

- Executed as a NOP. That is, it behaves as if it had failed the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babidaeb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babidaeb">Condition code check</a>.
