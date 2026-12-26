##### ​J1.2.100 SPESampleAddTimeStamp

##### J1.2.100 SPESampleAddTimeStamp

<div>

    // SPESampleAddTimeStamp()
    // =======================
    // Save the appropriate type of timestamp to sample storage.
    func SPESampleAddTimeStamp()
    begin
        let timestamp : TimeStamp = CollectTimeStamp();
        case timestamp of
            when TimeStamp_None =>
                SPESampleTimestampValid = FALSE;
            otherwise =>
                SPESampleTimestampValid = TRUE;
                SPESampleTimestamp = GetTimestamp(timestamp);
        end;
    end;

</div>
