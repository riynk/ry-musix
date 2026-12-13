/**
 * Rymusix Android version; upstream attribution is retained in NOTICE.
 * Metrolist Project (C) 2026
 * Licensed under GPL-3.0 | See NOTICE for contributors
 */

package com.rymusix.music.ui.screens.wrapped.pages

import androidx.compose.runtime.Composable
import androidx.compose.ui.res.stringResource
import com.rymusix.music.R
import com.rymusix.music.db.entities.SongWithStats

@Composable
fun WrappedTopSongScreen(
    topSong: SongWithStats?,
    isVisible: Boolean,
) {
    HeroPage(
        title = stringResource(R.string.wrapped_top_song_title),
        imageUrl = topSong?.thumbnailUrl,
        circle = false,
        name = topSong?.title ?: stringResource(R.string.wrapped_no_data),
        detail = topSong?.artistName ?: topSong?.artists?.joinToString { it.name },
        minutesLine = stringResource(R.string.wrapped_top_song_listening_time, (topSong?.timeListened ?: 0L) / 60000),
        imageDescription = stringResource(R.string.wrapped_top_song_album_art_content_description),
        isVisible = isVisible,
    )
}
