##### ​J1.2.197 APAS_OP

##### J1.2.197 APAS_OP

<div>

    // APAS_OP()
    // =========
    // Sets the PA Space of the address in the APASRecord to the target PA space. If the location
    // does not support the APAS instruction or cannot be associated with the indicated PASpace,
    // then the instruction has no effect on the location and does not generate an External abort.
    impdef func APAS_OP(apas : APASRecord)
    begin
        return;
    end;

</div>
