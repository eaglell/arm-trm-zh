##### ​J1.4.640 IsEventRegisterSet

##### J1.4.640 IsEventRegisterSet

<div>

    // IsEventRegisterSet()
    // ====================
    // Return TRUE if the Event Register of this PE is set, and FALSE if it is clear.
    func IsEventRegisterSet() => boolean
    begin
        return EventRegister == ‘1’;
    end;

</div>
