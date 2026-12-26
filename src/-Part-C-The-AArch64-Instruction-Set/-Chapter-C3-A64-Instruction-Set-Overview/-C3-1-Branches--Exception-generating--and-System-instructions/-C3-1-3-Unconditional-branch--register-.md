##### ​C3.1.3 Unconditional branch
(register)

##### C3.1.3 Unconditional branch (register)

Unconditional branch (register) instructions change the flow of execution unconditionally by setting the program counter to the value in a general-purpose register. The `BLR` instruction also writes the address of the sequentially following instruction to general-purpose register X30. The `RET` instruction behaves identically to `BR`, but provides an additional hint to the PE that this is a return from a subroutine. <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-1-Branches--Exception-generating--and-System-instructions/-C3-1-3-Unconditional-branch--register-?lang=en#tbl_chdgigef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-1-Branches--Exception-generating--and-System-instructions/-C3-1-3-Unconditional-branch--register-?lang=en#tbl_chdgigef">Table C3-3</a> shows Unconditional branch instructions that jump directly to an address held in a general-purpose register.

<div>

| Mnemonic | Instruction                  | See                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|----------|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `BLR`    | Branch with link to register | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-44-BLR?lang=en#isa_blr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-44-BLR?lang=en#isa_blr">BLR</a>   |
| `BR`     | Branch to register           | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-46-BR?lang=en#isa_br" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-46-BR?lang=en#isa_br">BR</a>        |
| `RET`    | Return from subroutine       | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-340-RET?lang=en#isa_ret">RET</a> |

Table C3-3 Unconditional branch instructions (register)

</div>
