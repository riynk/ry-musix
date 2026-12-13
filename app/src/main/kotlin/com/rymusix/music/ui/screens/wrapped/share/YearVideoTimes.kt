/**
 * Rymusix Android version; upstream attribution is retained in NOTICE.
 * Licensed under GPL-3.0 | See NOTICE for contributors
 */

package com.rymusix.music.ui.screens.wrapped.share

import android.util.Log
import com.rymusix.music.utils.ProblemLog

/**
 * How long each part of making the year video takes, written to the phone's log and to Report a
 * problem, so a slow phone can be told apart from a slow connection.
 */
internal object YearVideoTimes {
    fun ms(since: Long) = (System.nanoTime() - since) / 1_000_000

    fun note(message: String) {
        Log.i("YearVideo", message)
        ProblemLog.note("Year video", message)
    }
}
