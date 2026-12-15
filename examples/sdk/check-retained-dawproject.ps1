# SPDX-License-Identifier: MIT
# Reopen the one-region handoff with .NET ZIP and the upstream DAWproject schemas.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string] $Project,
    [Parameter(Mandatory)][string] $ProjectSchema,
    [Parameter(Mandatory)][string] $MetadataSchema,
    [Parameter(Mandatory)][string] $ReferenceWave,
    [Parameter(Mandatory)][long] $FirstFrame,
    [Parameter(Mandatory)][long] $EndFrame
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem

function Read-ValidatedXml($entry, [string] $schema) {
    if ($null -eq $entry -or $entry.Length -gt 65536) { throw 'Missing or oversized DAWproject XML.' }
    $settings = [System.Xml.XmlReaderSettings]::new()
    $settings.XmlResolver = $null
    $settings.DtdProcessing = [System.Xml.DtdProcessing]::Prohibit
    $settings.MaxCharactersInDocument = 65536
    $settings.ValidationType = [System.Xml.ValidationType]::Schema
    $settings.Schemas.XmlResolver = $null
    [void] $settings.Schemas.Add('', (Resolve-Path -LiteralPath $schema).Path)
    $stream = $entry.Open()
    try {
        $reader = [System.Xml.XmlReader]::Create($stream, $settings)
        try {
            $document = [System.Xml.XmlDocument]::new()
            $document.XmlResolver = $null
            $document.Load($reader)
            return ,$document
        } finally { $reader.Dispose() }
    } finally { $stream.Dispose() }
}

function Read-Seconds($node, [string] $attribute) {
    return [decimal]::Parse($node.GetAttribute($attribute), [System.Globalization.NumberStyles]::Float,
        [System.Globalization.CultureInfo]::InvariantCulture)
}

$path = (Resolve-Path -LiteralPath $Project).Path
$archive = [System.IO.Compression.ZipFile]::OpenRead($path)
try {
    if (@($archive.Entries).Count -ne 3) { throw 'Expected exactly the two documents and one audio member.' }
    $document = Read-ValidatedXml ($archive.GetEntry('project.xml')) $ProjectSchema
    $null = Read-ValidatedXml ($archive.GetEntry('metadata.xml')) $MetadataSchema
    $lane = $document.SelectSingleNode('/Project/Arrangement/Lanes')
    $trackLane = $lane.SelectSingleNode('Lanes')
    if ($null -eq $trackLane) {
        $clips = $lane.SelectSingleNode('Clips')
        $clipTrackId = $clips.track
    } else {
        $clips = $trackLane.SelectSingleNode('Clips')
        if ($trackLane.timeUnit -ne 'seconds' -or $clips.track -or $null -ne $lane.SelectSingleNode('Clips')) {
            throw 'The saved DAWproject has an unexpected track lane.'
        }
        $clipTrackId = $trackLane.track
    }
    if ($lane.track -or $null -eq $clips) { throw 'The saved DAWproject has an unexpected arrangement.' }
    $clip = $clips.SelectSingleNode('Clip')
    $audio = $clip.SelectSingleNode('Audio')
    $file = $audio.SelectSingleNode('File')
    $track = $document.SelectSingleNode('/Project/Structure/Track[@id="retained-track"]/Channel')
    $master = $document.SelectSingleNode('/Project/Structure/Track[@id="master-track"]/Channel')
    if ($lane.timeUnit -ne 'seconds' -or $clips.timeUnit -ne 'seconds' -or $clip.contentTimeUnit -ne 'seconds' -or
        $audio.timeUnit -ne 'seconds' -or $clip.enable -ne 'true' -or $audio.channels -ne '1' -or
        $audio.sampleRate -ne '48000' -or $clipTrackId -ne 'retained-track' -or
        $track.destination -ne $master.id -or $master.role -ne 'master' -or $track.Mute.value -ne 'false' -or
        $track.Volume.value -ne '1.0' -or $master.Volume.value -ne '1.0' -or
        $document.SelectNodes('//Devices | //Warps | //Sends').Count -ne 0 -or
        $document.SelectNodes('//Clip').Count -ne 1 -or $document.SelectNodes('//Track').Count -ne 2 -or
        $file.external -ne 'false' -or $file.path -ne 'audio/retained.wav') {
        throw 'The saved DAWproject route or audio time unit differs.'
    }

    $start = Read-Seconds $clip 'time'
    $duration = Read-Seconds $clip 'duration'
    $startFrame = [long] [decimal]::Round($start * 48000)
    $endFrameObserved = [long] [decimal]::Round(($start + $duration) * 48000)
    if ($startFrame -ne $FirstFrame -or $endFrameObserved -ne $EndFrame -or
        (Read-Seconds $clip 'playStart') -ne 0 -or (Read-Seconds $clip 'playStop') -ne $duration -or
        (Read-Seconds $audio 'duration') -ne $duration -or $clip.HasAttribute('loopStart') -or
        $clip.HasAttribute('loopEnd')) {
        throw 'The DAWproject clip frame range differs.'
    }

    $expected = Get-FileHash -LiteralPath $ReferenceWave -Algorithm SHA256
    $entry = $archive.GetEntry('audio/retained.wav')
    if ($null -eq $entry -or $entry.Length -gt 2000000) { throw 'Missing or oversized embedded WAV.' }
    $stream = $entry.Open()
    try { $embedded = Get-FileHash -InputStream $stream -Algorithm SHA256 }
    finally { $stream.Dispose() }
    if ($embedded.Hash -ne $expected.Hash) { throw 'The embedded WAV differs from the checked retained export.' }

    [ordered] @{
        format = 'OSTF-RetainedDawprojectReopened-1'
        dawprojectSha256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
        projectSchemaSha256 = (Get-FileHash -LiteralPath $ProjectSchema -Algorithm SHA256).Hash.ToLowerInvariant()
        metadataSchemaSha256 = (Get-FileHash -LiteralPath $MetadataSchema -Algorithm SHA256).Hash.ToLowerInvariant()
        targetFrameRange = @($startFrame, $endFrameObserved)
        waveSha256 = $embedded.Hash.ToLowerInvariant()
    } | ConvertTo-Json
} finally { $archive.Dispose() }
