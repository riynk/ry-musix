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
fun WrappedTop5SongsScreen(
    topSongs: List<SongWithStats>,
    isVisible: Boolean,
) {
    val minutes = stringResource(R.string.wrapped_artist_listening_time)
    TopFivePage(
        title = stringResource(R.string.wrapped_top_5_songs_title),
        items = topSongs,
        isVisible = isVisible,
        circle = false,
    ) { song ->
        val sub = listOfNotNull(song.artistName?.takeIf { it.isNotBlank() }, minutes.format((song.timeListened ?: 0L) / 60000)).joinToString(" · ")
        Triple(song.thumbnailUrl, song.title, sub)
    }
}
