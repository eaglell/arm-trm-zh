##### ​J1.4.782 ReportedPARShareability

##### J1.4.782 ReportedPARShareability

<div>

    // ReportedPARShareability()
    // =========================
    // The value returned in SH field can be the resulting attribute, as determined by any
    // permitted implementation choices and any applicable configuration bits, instead of
    // the value that appears in the translation table descriptor.
    impdef func ReportedPARShareability(sh : bits(2)) => bits(2)
    begin
        return sh;
    end;

</div>
