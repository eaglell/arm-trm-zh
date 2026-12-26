##### ​J1.4.781 ReportedPARAttrs

##### J1.4.781 ReportedPARAttrs

<div>

    // ReportedPARAttrs()
    // ==================
    // The value returned in this field can be the resulting attribute, as determined by any permitted
    // implementation choices and any applicable configuration bits, instead of the value that appears
    // in the translation table descriptor.
    impdef func ReportedPARAttrs(parattrs : bits(8)) => bits(8)
    begin
        return parattrs;
    end;

</div>
