package com.rymusix.innertube.pages

import com.rymusix.innertube.models.SongItem

data class PlaylistContinuationPage(
    val songs: List<SongItem>,
    val continuation: String?,
)
